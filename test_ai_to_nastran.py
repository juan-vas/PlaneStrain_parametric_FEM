import re

def format_field(val):
    """Formats a value into an 8-character fixed-width Nastran field."""
    s = str(val).strip()
    return f"{s:<8}"[:8]

def parse_optistruct_to_nastran(input_path, output_path):
    with open(input_path, 'r') as f:
        lines = f.readlines()

    sets = {}
    current_set_id = None
    in_bulk = False
    
    case_control_lines = []
    bulk_lines = []
    spc_cards = []
    spcd_cards = []

    i = 0
    while i < len(lines):
        raw_line = lines[i]
        line = raw_line.rstrip('\r\n')
        stripped = line.strip()

        # Skip empty lines
        if not stripped:
            i += 1
            continue

        # Preserve HyperMesh comments as standard Nastran comments
        if stripped.startswith('$'):
            if in_bulk:
                bulk_lines.append(line)
            else:
                case_control_lines.append(line)
            i += 1
            continue

        # Detect start of Bulk Data section
        if stripped.upper().startswith('BEGIN BULK'):
            in_bulk = True
            i += 1
            continue

        # --- CASE CONTROL SECTION ---
        if not in_bulk:
            # Replace OptiStruct (OPTI) output requests with Nastran (PLOT)
            cleaned_cc = re.sub(r'\(\s*OPTI\s*\)', '(PLOT)', line, flags=re.IGNORECASE)
            case_control_lines.append(cleaned_cc)
            i += 1
            continue

        # --- BULK DATA SECTION ---
        # 1. Parse OptiStruct SET definitions
        if stripped.upper().startswith('SET'):
            parts = stripped.split()
            if len(parts) >= 2 and parts[1].isdigit():
                current_set_id = int(parts[1])
                sets[current_set_id] = set()
                # Check if node IDs start on the same line after LIST
                if 'LIST' in [p.upper() for p in parts]:
                    list_idx = [p.upper() for p in parts].index('LIST')
                    for token in parts[list_idx + 1:]:
                        if token.isdigit():
                            sets[current_set_id].add(int(token))
            i += 1
            # Read continuation lines starting with '+'
            while i < len(lines) and lines[i].lstrip().startswith('+'):
                cont_parts = lines[i].lstrip()[1:].split()
                for token in cont_parts:
                    if token.isdigit():
                        sets[current_set_id].add(int(token))
                i += 1
            continue

        # 2. Remove OptiStruct LOADDEF card (Nastran references SPCD directly via LOAD = SID)
        if stripped.upper().startswith('LOADDEF'):
            i += 1
            continue

        # 3. Fix MAT1 card where G = 0 (leave G blank so Nastran computes G from E and NU)
        if stripped.upper().startswith('MAT1'):
            # Fixed-width parsing (8-char columns)
            card = line.ljust(80)
            mid = card[8:16].strip()
            e_val = card[16:24].strip()
            g_val = card[24:32].strip()
            nu_val = card[32:40].strip()
            rest = card[40:].rstrip()

            if g_val in ('0', '0.0', '0.'):
                g_val = ''
            
            new_mat1 = (
                format_field('MAT1') +
                format_field(mid) +
                format_field(e_val) +
                format_field(g_val) +
                format_field(nu_val) +
                rest
            ).rstrip()
            bulk_lines.append(new_mat1)
            i += 1
            continue

        # 4. Expand SPC / SPCD cards that reference GSET
        if stripped.upper().startswith(('SPC ', 'SPCD ')):
            card_type = stripped.split()[0].upper()
            card = line.ljust(80)
            sid = int(card[8:16].strip())
            g_or_set = int(card[16:24].strip())
            comp = card[24:32].strip()
            disp = float(card[32:40].strip())

            is_gset = False
            if i + 1 < len(lines) and 'GSET' in lines[i + 1].upper():
                is_gset = True
                i += 1  # Consume the '+ GSET' continuation line

            target_nodes = sorted(sets.get(g_or_set, [g_or_set])) if is_gset else [g_or_set]

            if card_type == 'SPC':
                spc_cards.append((sid, comp, disp, target_nodes))
            elif card_type == 'SPCD':
                spcd_cards.append((sid, comp, disp, target_nodes))
            i += 1
            continue

        # Keep all other standard cards (GRID, CQUAD4, CTRIA3, PSHELL, MAT8, etc.)
        bulk_lines.append(line)
        i += 1

    # --- WRITE NASTRAN 2025.2 FILE ---
    with open(output_path, 'w') as out:
        # Executive Control
        out.write("SOL 101\n")
        out.write("CEND\n")

        # Case Control
        for cc in case_control_lines:
            out.write(cc + "\n")

        # Bulk Data
        out.write("BEGIN BULK\n")
        out.write("PARAM,POST,-1\n")  # Standard output parameter for post-processing

        for b in bulk_lines:
            out.write(b + "\n")

        # Write expanded SPC / SPC1 cards
        for sid, comp, disp, nodes in spc_cards:
            if disp == 0.0:
                # Use compact SPC1 format for zero-displacement constraints
                fields = ["SPC1", sid, comp] + nodes
                for idx in range(0, len(fields), 9):
                    chunk = fields[idx:idx+9]
                    if idx == 0:
                        row = "".join(format_field(x) for x in chunk)
                    else:
                        row = format_field("+") + "".join(format_field(x) for x in chunk)
                    out.write(row.rstrip() + "\n")
            else:
                # Write individual SPC cards for non-zero displacements
                for nid in nodes:
                    row = (
                        format_field("SPC") +
                        format_field(sid) +
                        format_field(nid) +
                        format_field(comp) +
                        format_field(disp)
                    )
                    out.write(row.rstrip() + "\n")

        # Write expanded SPCD cards (in Nastran, SPCD nodes must also be constrained in SPC)
        for sid, comp, disp, nodes in spcd_cards:
            for nid in nodes:
                row = (
                    format_field("SPCD") +
                    format_field(sid) +
                    format_field(nid) +
                    format_field(comp) +
                    format_field(disp)
                )
                out.write(row.rstrip() + "\n")

        out.write("ENDDATA\n")

if __name__ == "__main__":
    target_directory = r'C:\Users\juanv\Documents\Work\01 Politecnico de Madrid\99 TFM\16 Gap implementation\Laminate_01_Defect_2_at_05_w_1.00\\'
    input_bdf = target_directory + "input_analysis.bdf"   # Replace with your actual filename
    output_bdf = target_directory + "output_nastran.bdf"
    parse_optistruct_to_nastran(input_bdf, output_bdf)
    print(f"Successfully converted '{input_bdf}' to '{output_bdf}' for Nastran 2025.2.")

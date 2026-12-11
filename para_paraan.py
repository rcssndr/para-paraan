# ============================================================
#   SECTION 1: STOP INPUT
# ============================================================

def get_stops_from_user():
    # collects exactly 4 stop definitions from the user

    print("\n" + "=" * 60)
    print("  STOP SETUP")
    print("  Define exactly 4 stops.")
    print("  Each stop is auto-assigned a 2-bit binary code.")
    print("=" * 60)

    # dictionary within a dictionary
    # struct {"letter":{"name": [user_input], "bits": (b1, b2)}}
    stops = {}

    binary_assignments = [(0,0), (0,1), (1,0), (1,1)]
    binary_labels      = ["00",  "01",  "10",  "11" ]

    for i in range(4):
        print(f"\n  Stop {i+1} of 4  "
            f"(will be encoded as {binary_labels[i]})")

        # get a unique single-letter stop code
        while True:
            code = input("    Enter stop code "
                        "(single letter): ").strip().upper()

            # input validation
            if len(code) != 1 or not code.isalpha():
                print("    Please enter a single letter only.")
                continue

            if code in stops:
                print("    That code is already used. "
                    "Choose another.")
                continue

            break

        # get the full name of the stop
        name = input(f"    Enter full name "
                    f"for '{code}': ").strip()
        
        # storing inputs for each stop in the dictionary
        stops[code] = {
            "name": name,
            "bits": binary_assignments[i]
        }

        print(f"    Registered: [{code}] {name} "
            f"= {binary_labels[i]}")

    # show summary for verification
    print("\n  Stop definitions confirmed:")
    for code, data in stops.items():
        b1, b2 = data["bits"]
        print(f"    {code} ({b1}{b2})  {data['name']}")

    return stops


# ============================================================
#   SECTION 2: ROUTE INPUT
# ============================================================

def get_routes_from_user(stops):
    # collects route definitions from the user
    # any stop appearing earlier is a valid origin for any stop appearing after it

    print("\n" + "=" * 60)
    print("  ROUTE SETUP")
    print("  Define routes as ordered sequences of stops.")
    print("=" * 60)

    available = list(stops.keys())
    print(f"\n  Available stop codes: {', '.join(available)}")

    # dictionary within a dictionary
    # structure: { "R1": {"stops": ["D","A","B"], "name": "tagbak to sm"} }
    routes = {}

    # get number of routes from user
    while True:
        try:
            num_routes = int(input(
                "\n  How many routes? (1-8): "))
            if 1 <= num_routes <= 8:
                break
            print("  Please enter a number between 1 and 8.")
        except ValueError:
            print("  Please enter a valid number.")

    for i in range(num_routes):
        # auto-generated route IDs
        route_id = f"R{i+1}"

        print(f"\n  Route {route_id}:")

        # get route name
        route_name = input(
            f"    Enter a name for {route_id}: ").strip()

        # get ordered stop sequence
        while True:
            raw = input(
                f"    Enter stops in order "
                f"(e.g. {' '.join(available[:3])}): ")

            stop_sequence = raw.strip().upper().split()
            
            # input validations:

            # need at least 2 stops for any trip
            if len(stop_sequence) < 2:
                print("    A route needs at least 2 stops.")
                continue

            # all codes must be defined stops
            invalid = [s for s in stop_sequence
                    if s not in stops]
            if invalid:
                print(f"    Unknown stop codes: "
                    f"{', '.join(invalid)}")
                print(f"    Available: {', '.join(available)}")
                continue

            # no duplicate stops in one route
            if len(stop_sequence) != len(set(stop_sequence)):
                print("    A stop cannot appear twice "
                    "in the same route.")
                continue

            break

        routes[route_id] = {
            "stops": stop_sequence,
            "name":  route_name
        }

        path_str = " -> ".join(
            f"{s}({stops[s]['name']})"
            for s in stop_sequence
        )
        print(f"    Registered: {route_id}: {path_str}")

    # summary
    print("\n  Route definitions confirmed:")
    for rid, data in routes.items():
        path = " -> ".join(data["stops"])
        print(f"    {rid}: {path}  ({data['name']})")

    return routes


# ============================================================
#   SECTION 3: VALID TRIP DERIVATION
# ============================================================

def derive_valid_trips(stop_sequence):
    # valid trip derivation
    # acts like an adjacency list for easy referral
    # valid trip is any (origin, dest) pair where origin comes first before dest in a route

    valid_trips = set()

    for i in range(len(stop_sequence)):
        for j in range(i + 1, len(stop_sequence)):
            origin      = stop_sequence[i]
            destination = stop_sequence[j]
            valid_trips.add((origin, destination))

    return valid_trips


# ============================================================
#   SECTION 4: DECODER SIMULATION
# ============================================================

def decoder_2to4(input_val, stops, direction, mode):
    # 2-to-4 bit decoder
    # direction = 'encode' : stop code/letter to binary
    # direction = 'decode' : binary to stop code/letter

    if direction == "encode":
        # input_val is a stop code letter (e.g. "B")
        # output: its 2-bit binary encoding

        if input_val not in stops:
            return None, None

        b1, b2 = stops[input_val]["bits"]
        name   = stops[input_val]["name"]

        if mode == "detailed":
            print(f"      Input  : {input_val} ({name})")
            print(f"      Output : bit1={b1}, bit2={b2}"
                f"  ->  binary {b1}{b2}")

        return b1, b2

    elif direction == "decode":
        # input_val is a (b1,b2) tuple
        # output: the stop letter with those bits

        for code, data in stops.items():
            if data["bits"] == input_val:
                name = data["name"]

                if mode == "detailed":
                    b1, b2 = input_val
                    print(f"      Input  : binary {b1}{b2}")
                    print(f"      Output : {code} ({name})")

                return code, name

        return None, None


# ============================================================
#   SECTION 5: TRUTH TABLE CONSTRUCTION
# ============================================================

def build_truth_table(valid_trips, stops, mode):
    # builds the 16-row truth table for one route
    # truth table constructor
    # uses integer bit extraction
    
    # dict
    # struct {row: val}
    truth_table = {}

    for row in range(16):
        o1 = (row >> 3) & 1   # bit 3 (most significant)
        o2 = (row >> 2) & 1   # bit 2
        d1 = (row >> 1) & 1   # bit 1
        d2 =  row       & 1   # bit 0 (least significant)

        origin, _ = decoder_2to4(
            (o1, o2), stops,
            direction="decode",
            mode="simple"
        )
        dest, _ = decoder_2to4(
            (d1, d2), stops,
            direction="decode",
            mode="simple"
        )

        # check if this pair is a valid trip on this route
        if (origin, dest) in valid_trips:
            truth_table[row] = 1
        else:
            truth_table[row] = 0

    return truth_table


def get_minterms(truth_table):
    # minterm extractor

    return [row for row, val in truth_table.items()
            if val == 1]


# ============================================================
#   SECTION 5: QUINE-McCLUSKEY
# ============================================================

def count_ones(n):
    # counts how many bits are 1 in integer n
    # verify groupings
    count = 0
    while n > 0:
        count += n & 1      # checks if rightmost bit is 1
        n >>= 1             # shift right to check next bit
    return count


def can_combine(a, b):
    # two minterms can be combined into a group if they differ in exactly ONE bit pos
    # differing bit becomes don't care
    # if exactly one bit differs, then diff is a power of 2

    diff = a ^ b  # XOR  

    # checks if diff is a power of 2
    if diff == 0:
        return -1   # identical, cannot combine

    if (diff & (diff - 1)) == 0:
        return diff

    return -1   # more than one bit differs, cannot combine


def get_prime_implicants(minterms):
    # main combining loop of quine-mccluskey
    # aach term is stored as (mask, value)
    # value: bit pattern of the group
    # mask:  which bits have been cancelled (don't cares)

    # edge case: no minterms = no prime implicants
    if not minterms:
        return []

    # initialization, each minterm is its own term
    # mask = 0 because no bits have been cancelled yet
    current = set()
    for m in minterms:
        current.add((0, m))

    prime_implicants = set()

    while current:
        next_round   = set()     # terms merged for this round
        used         = set()     # terms merged with something, NOT a prime implicant (absorbed into a larger group)
        current_list = list(current)    #converts set to list for index pairs

        for i in range(len(current_list)):
            for j in range(i + 1, len(current_list)):

                mask_a, val_a = current_list[i]
                mask_b, val_b = current_list[j]

            
                if mask_a != mask_b:
                    continue    # terms can only merge if they have the same mask

                diff = can_combine(val_a, val_b)

                if diff != -1:
                    new_mask = mask_a | diff    # OR marks the newly cancelled bit

                    new_val = val_a & val_b     # AND keeps bits that are the same

                    next_round.add((new_mask, new_val))
                    used.add(current_list[i])
                    used.add(current_list[j])

        # terms not used in any merge are prime implicants
        # no merge means its reduced as far as possible
        for term in current:
            if term not in used:
                prime_implicants.add(term)

        current = next_round

    return list(prime_implicants)


def implicant_covers(mask, value, minterm):
    # checks if prime implicant covers a minterm
    # cover = ignoring don't care, remaining bits of the two match

    return (minterm & ~mask) == (value & ~mask)


def get_essential_prime_implicants(prime_implicants,
                                minterms):
    # coverage table
    # dict within a dict
    # struct {"coverage": {"m": pi}}

    # selects min set of PIs that cover every minterm at least once  
    coverage = {}
    for m in minterms:
        coverage[m] = []
        for pi in prime_implicants:
            mask, value = pi
            if implicant_covers(mask, value, m):
                coverage[m].append(pi)

    selected    = []        # PIs chosen for final SOP expression
    covered     = set()     # minterms covered by selected PIs

    # finding essential PI
    # essential PI = only PI covering a minterm
    for m, pis in coverage.items():
        if len(pis) == 1:
            pi = pis[0]
            if pi not in selected:
                selected.append(pi)

                # mark all covered minterms by this pi 
                for m2 in minterms:
                    if implicant_covers(pi[0], pi[1], m2):
                        covered.add(m2)     

    # greedily cover remaining minterms
    remaining = set(minterms) - covered

    while remaining:
        best_pi    = None
        best_count = -1

        for pi in prime_implicants:
            if pi in selected:
                continue

            count = sum(
                1 for m in remaining
                if implicant_covers(pi[0], pi[1], m)
            )   # count how many remaining minterms this PI will cover

            # keep track of most useful PI
            if count > best_count:
                best_count = count
                best_pi    = pi

        # safety exit (prevents infite loop) if something unexpected happens
        if best_pi is None:
            break

        selected.append(best_pi)
        for m in list(remaining):
            if implicant_covers(
                best_pi[0], best_pi[1], m
            ):
                remaining.remove(m)

    return selected     # returns minimum list of PIs whose terms together form the minimized SOP expression


def get_minimized_sop(minterms):
    # returns essential PI
    # combines every function to form quine-mccluskey

    if not minterms:
        return []

    # stage 1: find all PIs via combining
    prime_implicants = get_prime_implicants(minterms)
    # stage 2 & 3: build coverage table and select minimum set
    essential_pis    = get_essential_prime_implicants(
                        prime_implicants, minterms)
    return essential_pis


# ============================================================
#   SECTION 6: SOP TERM DISPLAY
# ============================================================

def implicant_to_sop_term(mask, value, var_names):
    # converts a PI into human-readable Boolean term
    # if its bit in mask is 1: skip (don't care)
    # if its bit in value is 1: add name (e.g. "O1")
    # if its bit in value is 0: add complement (e.g. "O1'")

    term_parts = []

    for i, name in enumerate(var_names):
    # bit positions go 3,2,1,0 for O1,O2,D1,D2
    # i=0 → O1 → bit 3 (most significant), i=3 → D2 → bit 0 (least significant)
        bit_pos  = 3 - i

        bit_mask = 1 << bit_pos
        # create a mask with only this bit set
        # e.g. bit_pos=3 → bit_mask=1000 in binary=8

        if mask & bit_mask:
            continue    # don't care, do not include

        elif value & bit_mask:
            term_parts.append(name)
            # bit is 1 in value → variable appears
            # uncomplemented (e.g. "O1")

        else:
            term_parts.append(name + "'")
            # bit is 0 in value → variable appears
            # complemented (e.g. "O1'")

    return ".".join(term_parts)


def pis_to_sop_string(essential_pis):
    # converts the full list of essential PIs into a complete SOP expression string

    # fixed variable names for 4-variable system
    var_names = ["O1", "O2", "D1", "D2"]
    terms = []

    for mask, value in essential_pis:
        term = implicant_to_sop_term(mask, value, var_names)
        terms.append(term)

    # no terms means the expression is always 0
    if not terms:
        return "0"

    return " + ".join(terms)


# ============================================================
#   SECTION 7: K-MAP DISPLAY
# ============================================================

def display_kmap(minterms, route_id, essential_pis):
    # displays the 4-variable k-map grid

    gray_order  = [0b00, 0b01, 0b11, 0b10]
    gray_labels = ["00", "01", "11", "10"]

    print(f"\n  {route_id} K-Map  "
        f"(minterms: {sorted(minterms)})")
    print()
    print("            D1D2")
    print("          00  01  11  10")
    print("        +----+----+----+----+")

    for r_idx, o_bits in enumerate(gray_order):
        o1 = (o_bits >> 1) & 1
        o2 =  o_bits       & 1

        row_cells = ""
        for c_idx, d_bits in enumerate(gray_order):
            d1 = (d_bits >> 1) & 1
            d2 =  d_bits       & 1

            row_num = (o1<<3) | (o2<<2) | (d1<<1) | d2

            val = 1 if row_num in minterms else 0
            row_cells += f"  {val} |"

        row_label = gray_labels[r_idx]
        if r_idx == 0:
            print(f"  O1O2  |{row_cells}  {row_label}")
        else:
            print(f"        |{row_cells}  {row_label}")

        if r_idx < 3:
            print("        +----+----+----+----+")
        else:
            print("        +----+----+----+----+")

    print("          " + "  ".join(gray_labels))

    # show groups identified by quine-mccluskey
    var_names = ["O1", "O2", "D1", "D2"]
    print(f"\n  Groups (from Quine-McCluskey):")
    for mask, value in essential_pis:
        covered = sorted([m for m in minterms
                        if implicant_covers(
                            mask, value, m)])
        term = implicant_to_sop_term(
            mask, value, var_names)
        print(f"    {set(covered)} -> {term}")


# ============================================================
#   SECTION 9: SOP EVALUATION
# ============================================================

def evaluate_sop(essential_pis, o1, o2, d1, d2):
    # evaluates the minimized SOP expression against passenger's orig/dest in binary
    # an SOP evaluates to 1 if AT LEAST ONE term is 1
    # a term evaluates to 1 if ALL its literals are 1

    inputs = [o1, o2, d1, d2]
    # so they can be indexed by position matching variable order

    for mask, value in essential_pis:
        # check each prime implicant term
        term_is_one = True      # assume this term is 1 until proven otherwise
        

        for i in range(4):
            bit_pos  = 3 - i
            bit_mask = 1 << bit_pos

            if mask & bit_mask:
                continue    # bit is don't care, skip

            expected = (value >> bit_pos) & 1
            # what value does this variable need to be for this term to be satisfied?

            actual = inputs[i]
            # what did the passenger's input give?

            if expected != actual:
                term_is_one = False
                break
                # literal is not satisfied
                # move on to next term as it breaks curr term (0)

        if term_is_one:
            return 1    # if at least one term is 1, the whole SOP is 1, route is valid

    return 0    # SOP is 0, route is not valid


# ============================================================
#   SECTION 10: OR GATE
# ============================================================

def or_gate(route_outputs, mode):
    # simulates an OR gate across all route outputs

    if mode == "detailed":
        print("\n--- OR GATE ---")
        
        # show each route's individual output before combining them
        for route_id, val in route_outputs.items():
            print(f"    {route_id} = {val}")

        vals   = " OR ".join(
            str(v) for v in route_outputs.values())
        
        # any() returns True if at least one value is 1
        result = 1 if any(
            v == 1 for v in route_outputs.values()
        ) else 0
        print(f"\n    V = {vals} = {result}")
    else:
        result = 1 if any(
            v == 1 for v in route_outputs.values()
        ) else 0

    return result


# ============================================================
#   SECTION 11: MODE SELECTION
# ============================================================

def get_mode_from_user():
    # asks the user which output mode they want
    
    print("  SELECT OUTPUT MODE")
    print("=" * 60)
    print("  [1]  Simple Mode   -  input and results only")
    print("  [2]  Detailed Mode -  shows all background work")
    print("         (truth tables, Quine-McCluskey,")
    print("          K-Maps, decoder steps, SOP evaluation)")

    while True:
        choice = input("\n  Enter choice (1 or 2): ").strip()
        if choice == "1":
            print("\n  Simple Mode selected.")
            return "simple"
        elif choice == "2":
            print("\n  Detailed Mode selected.")
            return "detailed"
        else:
            print("  Please enter 1 or 2.")


# ============================================================
#   SECTION 12: DISPLAY HELPERS
# ============================================================

def display_combined_truth_table(routes, all_truth_tables,
                                stops):
    # sisplays all routes' truth tables side by side

    print("\n--- COMBINED TRUTH TABLE ---")
    header = "  O1 O2 D1 D2 | Origin -> Dest |"
    for rid in routes:
        header += f"  {rid}"
    print(header)
    print("  " + "-" * len(header))

    for row in range(16):
        o1 = (row >> 3) & 1
        o2 = (row >> 2) & 1
        d1 = (row >> 1) & 1
        d2 =  row       & 1

        origin, _ = decoder_2to4(
            (o1,o2), stops, "decode", "simple")
        dest, _   = decoder_2to4(
            (d1,d2), stops, "decode", "simple")

        row_str  = f"   {o1}  {o2}  {d1}  {d2} |"
        row_str += f"   {origin}  ->  {dest}    |"
        for rid in routes:
            val = all_truth_tables[rid][row]
            row_str += f"   {val} "
        print(row_str)


def display_result(origin_input, dest_input, stops,
                routes, route_outputs, v, o1, o2,
                d1, d2):
    # displays the final result (applicable in both modes)

    print("\n" + "=" * 60)
    print("  RESULT")
    print("=" * 60)

    o_name = stops[origin_input]["name"]
    d_name = stops[dest_input]["name"]
    print(f"  Origin      : {o_name}"
        f"  [{origin_input} -> {o1}{o2}]")
    print(f"  Destination : {d_name}"
        f"  [{dest_input} -> {d1}{d2}]")
    print()

    valid_routes = []
    for route_id, val in route_outputs.items():
        symbol = "  VALID" if val == 1 else "  NOT VALID"
        marker = "+" if val == 1 else "x"
        print(f"  {route_id}  {routes[route_id]['name']}")
        print(f"       [{marker}]{symbol}")
        if val == 1:
            valid_routes.append(route_id)

    print()
    if valid_routes:
        print("  [+] A valid route exists!")
        if len(valid_routes) == 1:
            r = valid_routes[0]
            print(f"  Board Route {r}: "
                f"{routes[r]['name']}")
        else:
            print("  You may board any of:")
            for r in valid_routes:
                print(f"    {r}: {routes[r]['name']}")
    else:
        print("  [x] No valid direct route "
            "found for your trip.")
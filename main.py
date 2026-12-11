from para_paraan import *

def main():
    print("=" * 60)
    print("        PARA-PARAAN!")
    print("  Boolean Logic-Based Route Validity Checker")
    print("=" * 60)

    # ==================================================
    # PHASE 1: user defines stops, routes, and mode runs
    # ==================================================

    stops  = get_stops_from_user()
    routes = get_routes_from_user(stops)
    mode   = get_mode_from_user()

    # ==================================================
    # PHASE 2: builds the logic system
    # runs once, results reused for every query
    # ==================================================

    print("\n" + "=" * 60)
    print("  BUILDING LOGIC SYSTEM...")
    print("=" * 60)

    all_valid_trips   = {}
    all_truth_tables  = {}
    all_minterms      = {}
    all_essential_pis = {}
    all_sop_strings   = {}

    for route_id, route_data in routes.items():
        stop_sequence = route_data["stops"]

        # step 1: derive valid trips from route order
        valid_trips = derive_valid_trips(stop_sequence)
        all_valid_trips[route_id] = valid_trips

        if mode == "detailed":
            print(f"\n  {route_id} valid trips: "
                f"{valid_trips}")

        # step 2: build truth table dynamically
        truth_table = build_truth_table(
            valid_trips, stops, mode)
        all_truth_tables[route_id] = truth_table

        # step 3: extract minterms
        minterms = get_minterms(truth_table)
        all_minterms[route_id] = minterms

        if mode == "detailed":
            print(f"  {route_id} minterms: "
                f"{sorted(minterms)}")

        # step 4: run quine-mccluskey
        essential_pis = get_minimized_sop(minterms)
        all_essential_pis[route_id] = essential_pis

        # step 5: convert to readable SOP string
        sop_string = pis_to_sop_string(essential_pis)
        all_sop_strings[route_id] = sop_string

        # step 6: display k-map (detailed mode only)
        if mode == "detailed":
            display_kmap(minterms, route_id,
                        essential_pis)
            print(f"\n  Minimized SOP: "
                f"{route_id} = {sop_string}")

    # show combined truth table in detailed mode
    if mode == "detailed":
        display_combined_truth_table(
            routes, all_truth_tables, stops)

    print("\n  Logic system ready.")

    # ==================================================
    # PHASE 3: passenger queries
    # uses the pre-built SOPs from phase 2
    # ==================================================

    while True:
        print("\n" + "=" * 60)
        print("  PASSENGER INPUT")
        print("=" * 60)

        # display available stops
        print("\n  Available stops:")
        for code, data in stops.items():
            b1, b2 = data["bits"]
            print(f"    [{code}]  {data['name']}"
                f"  ({b1}{b2})")

        # get valid origin input
        while True:
            origin_input = input(
                "\n  Enter origin stop code: "
            ).strip().upper()
            if origin_input in stops:
                break
            print(f"  Invalid. "
                f"Choose from: "
                f"{', '.join(stops.keys())}")

        # get valid destination input
        while True:
            dest_input = input(
                "  Enter destination stop code: "
            ).strip().upper()
            if dest_input not in stops:
                print(f"  Invalid. "
                    f"Choose from: "
                    f"{', '.join(stops.keys())}")
                continue
            if dest_input == origin_input:
                print("  Destination cannot equal origin.")
                continue
            break

        # decoding
        if mode == "detailed":
            print("\n--- DECODING ---")
            print("  Decoder 1 (Origin):")

        o1, o2 = decoder_2to4(
            origin_input, stops, "encode", mode)

        if mode == "detailed":
            print("  Decoder 2 (Destination):")

        d1, d2 = decoder_2to4(
            dest_input, stops, "encode", mode)

        # SOP evaluation per route
        if mode == "detailed":
            print(f"\n--- SOP EVALUATION ---")
            print(f"  Inputs: O1={o1}, O2={o2},"
                f" D1={d1}, D2={d2}\n")

        route_outputs = {}

        for route_id in routes:
            result = evaluate_sop(
                all_essential_pis[route_id],
                o1, o2, d1, d2
            )
            route_outputs[route_id] = result

            if mode == "detailed":
                sop_str = all_sop_strings[route_id]
                symbol  = "[+]" if result == 1 else "[x]"
                print(f"  {route_id} = {sop_str}")
                print(f"       -> {result}  {symbol}\n")

        # OR gate
        v = or_gate(route_outputs, mode)

        # final result
        # shown in both modes
        display_result(
            origin_input, dest_input,
            stops, routes, route_outputs,
            v, o1, o2, d1, d2
        )

        # ask for another query
        print()
        again = input(
            "  Check another trip? (Y/N): "
        ).strip().upper()

        if again != "Y":
            print("\n  Thank you for using PARA-PARAAN!")
            print("=" * 60)
            break

if __name__ == "__main__":
    main()
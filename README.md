# PARA-PARAAN! : A Boolean Logic-Based Route Validity Checker
CMSC 130 Final Project
 
---
 
## Purpose
 
This project aims to apply the topics tackled in CMSC 130, specifically boolean logic minimization techniques, to aid commutes around Iloilo City. By dynamically generating a logic system from user-defined jeepney routes and stop configurations, this project shows how these abstract concepts can be a solution to real-world problems.
 
## Reason
 
For passengers, especially tourists or visitors, and even some of the locals, the new jeepney routes implemented are often difficult to navigate. With multiple routes operating at the same time, identifying a valid ride can be both confusing and time-consuming. This project addresses that problem by designing a Python-based digital logic system that dynamically constructs truth tables, performs K-map minimization at runtime, and simulates combinational circuits to automatically indicate whether a valid jeepney route is available for a passenger based on whether a specific route will pass through their location and destination.
 
## Objectives
 
1. Dynamically generate a digital representation of a local transit map by accepting user-defined routes and stops at runtime, encoding stops as binary inputs, and creating truth tables to map all possible origin-destination combinations to a valid jeepney route.
2. Develop a runtime minimization system applying the Quine-McCluskey algorithm and its logic to extract the minimized SOP expression and display it using a 4-variable K-map grid with identified groupings for visual verification.
3. Simulate two combinational circuits in Python:
   - a) A 2-to-4 Decoder to translate the passenger's selected origin and destination stops into their binary equivalents and vice versa
   - b) An OR gate to combine all valid route outputs into a single result.
4. Code the program in a standard language (Python) as a functional terminal-based tool (or with a GUI, depending on the time constraints) that accepts dynamic route definitions each run and produces correct, verified outputs for any valid route configuration.
 
## Methodology
 
### Computation Phase (runs once per session)
 
#### Step 1: Route and Stop Definition
 
At the start of each program run, the system accepts a user-defined set of stops and their binary encodings, as well as the definition of each route (an ordered sequence of stops), which is also user-defined. Valid origin-destination pairs will then be generated from the inputs following the logic that "any stop that appears earlier in the route is a valid origin for any stop that appears after it." Meaning, valid trips per route are not hardcoded but rather computed from the user-defined route definitions.
 
#### Step 2: Dynamic Truth Table Construction
 
For each route, a 16-row truth table is constructed using O1, O2, D1, and D2 as inputs. For each of the 16 possible input combinations, the program decodes the binary values back to the stop identifiers and checks whether that origin-destination pair exists in the route's computed valid trips. A route output is set to 1 if it is valid, 0 otherwise. Since truth tables are built from runtime route definitions, then a different truth table will be generated each program run based on what the user encoded.
 
#### Step 3: Quine-McCluskey Minimization and K-Map Visualization
 
For each route, the program accepts the minterms of each truth table as input and uses Quine-McCluskey to determine all prime implicants and derive the minimized SOP expression. The resulting groupings are then mapped onto a 4-variable K-map as a visual verification of the minimization result. No SOP expression is hardcoded but rather generated from the route definitions each program run.
 
### Checking Phase (may run more than once; runs per passenger)
 
#### Step 4: Passenger Input
 
After route definitions are loaded, the passenger selects their origin and destination from a list of available stops.
 
#### Step 5: Decoding
 
Two 2-to-4 decoders translate the passenger's selected stops into 2-bit binary values:
 
- Decoder 1 decodes the origin stop (O1, O2)
- Decoder 2 decodes the destination stop (D1, D2)
 
#### Step 6: SOP Evaluation and OR Gate Simulation
 
Each minimized SOP expression is evaluated against the passenger's binary-encoded origin and destination inputs. The individual route outputs (R1, R2, R3, R4) are then passed through a simulated OR gate to combine it into a single final output that indicates whether a valid route that can cater to the passenger's trip exists.
 
#### Step 7: Output and Deployment
 
All program outputs, K-map grids, and test results are compiled into a final program that is deployable via terminal or with GUI.
 
---
 
## Sample Program Run / Flow
 
```
PARA-PARAAN!
Boolean Logic-Based Jeepney Route Validity Checker
```
 
### COMPUTING PHASE
 
#### STEP 1: ROUTE AND STOP DEFINITION
 
```
STOP DEFINITIONS
P (00): City Hall
Q (01): Central Market
R (10): Robinson's Place
S (11): Airport
 
ROUTE DEFINITIONS
X1: P → Q → R (City Hall → Central Market → Robinson's)
X2: P → Q → S (City Hall → Central Market → Airport)
X3: R → Q → P (Robinson's → Central Market → City Hall)
X4: S → Q → P (Airport → Central Market → City Hall)
 
Deriving valid trips from route order...
 
VALID TRIPS
X1 valid trips: P→Q, P→R, Q→R
X2 valid trips: P→Q, P→S, Q→S
X3 valid trips: R→Q, R→P, Q→P
X4 valid trips: S→Q, S→P, Q→P
```
 
#### STEP 2: DYNAMIC TRUTH TABLE CONSTRUCTION
 
```
Building 16-row truth tables...
 
O1 O2 D1 D2 | Origin → Dest | X1 X2 X3 X4
------------------------------------------------
0  0  0  0  | P → P | 0  0  0  0
0  0  0  1  | P → Q | 1  1  0  0
0  0  1  0  | P → R | 1  0  0  0
0  0  1  1  | P → S | 0  1  0  0
0  1  0  0  | Q → P | 0  0  1  1
0  1  0  1  | Q → Q | 0  0  0  0
0  1  1  0  | Q → R | 1  0  0  0
0  1  1  1  | Q → S | 0  1  0  0
1  0  0  0  | R → P | 0  0  1  0
1  0  0  1  | R → Q | 0  0  1  0
1  0  1  0  | R → R | 0  0  0  0
1  0  1  1  | R → S | 0  0  0  0
1  1  0  0  | S → P | 0  0  0  1
1  1  0  1  | S → Q | 0  0  0  1
1  1  1  0  | S → R | 0  0  0  0
1  1  1  1  | S → S | 0  0  0  0
```
 
#### STEP 3: QUINE-MCCLUSKEY MINIMIZATION AND K-MAP VISUALIZATION
 
```
Extracting minterms...
X1 minterms: {1, 2, 6}
X2 minterms: {1, 3, 7}
X3 minterms: {4, 8, 9}
X4 minterms: {4, 12, 13}
 
Running Quine-McCluskey on each route...
 
X1:
Prime implicants found:
{2, 6} → O1'·D1·D2' (O2 cancelled)
{1} → O1'·O2'·D1'·D2 (no reduction)
Minimized SOP: X1 = O1'·D1·D2' + O1'·O2'·D1'·D2
 
X2:
Prime implicants found:
{3, 7} → O1'·D1·D2 (O2 cancelled)
{1} → O1'·O2'·D1'·D2 (no reduction)
Minimized SOP: X2 = O1'·D1·D2 + O1'·O2'·D1'·D2
 
X3:
Prime implicants found:
{8, 9} → O1·O2'·D1' (D2 cancelled)
{4} → O1'·O2·D1'·D2' (no reduction)
Minimized SOP: X3 = O1·O2'·D1' + O1'·O2·D1'·D2'
 
X4:
Prime implicants found:
{12, 13} → O1·O2·D1' (D2 cancelled)
{4} → O1'·O2·D1'·D2' (no reduction)
Minimized SOP: X4 = O1·O2·D1' + O1'·O2·D1'·D2'
```
 
**X1 K-Map (minterms: 1, 2, 6)**
 
```
          D1D2
        00  01  11  10
      ┌───┬───┬───┬───┐
O1O2  │   │   │   │   │
 00   │ 0 │ 1 │ 0 │ 1 │
 01   │ 0 │ 0 │ 0 │ 1 │  ← Group A (size 2)
 11   │ 0 │ 0 │ 0 │ 0 │
 10   │ 0 │ 0 │ 0 │ 0 │
      └───┴───┴───┴───┘
 
Group A: {2, 6} → O1'·D1·D2'
Group B: {1} → O1'·O2'·D1'·D2
SOP: O1'·D1·D2' + O1'·O2'·D1'·D2
```
 
**X2 K-Map (minterms: 1, 3, 7)**
 
```
          D1D2
        00  01  11  10
      ┌───┬───┬───┬───┐
O1O2  │   │   │   │   │
 00   │ 0 │ 1 │ 1 │ 0 │
 01   │ 0 │ 0 │ 1 │ 0 │  ← Group A (size 2)
 11   │ 0 │ 0 │ 0 │ 0 │
 10   │ 0 │ 0 │ 0 │ 0 │
      └───┴───┴───┴───┘
 
Group A: {3, 7} → O1'·D1·D2
Group B: {1} → O1'·O2'·D1'·D2
SOP: O1'·D1·D2 + O1'·O2'·D1'·D2
```
 
**X3 K-Map (minterms: 4, 8, 9)**
 
```
          D1D2
        00  01  11  10
      ┌───┬───┬───┬───┐
O1O2  │   │   │   │   │
 00   │ 0 │ 0 │ 0 │ 0 │
 01   │ 1 │ 0 │ 0 │ 0 │
 11   │ 0 │ 0 │ 0 │ 0 │
 10   │ 1 │ 1 │ 0 │ 0 │  ← Group A (size 2)
      └───┴───┴───┴───┘
 
Group A: {8, 9} → O1·O2'·D1'
Group B: {4} → O1'·O2·D1'·D2'
SOP: O1·O2'·D1' + O1'·O2·D1'·D2'
```
 
**X4 K-Map (minterms: 4, 12, 13)**
 
```
          D1D2
        00  01  11  10
      ┌───┬───┬───┬───┐
O1O2  │   │   │   │   │
 00   │ 0 │ 0 │ 0 │ 0 │
 01   │ 1 │ 0 │ 0 │ 0 │
 11   │ 1 │ 1 │ 0 │ 0 │  ← Group A (size 2)
 10   │ 0 │ 0 │ 0 │ 0 │
      └───┴───┴───┴───┘
 
Group A: {12, 13} → O1·O2·D1'
Group B: {4} → O1'·O2·D1'·D2'
SOP: O1·O2·D1' + O1'·O2·D1'·D2'
```
 
### CHECKING PHASE
 
#### STEP 4: PASSENGER INPUT
 
```
Available stops:
[P] City Hall
[Q] Central Market
[R] Robinson's Place
[S] Airport
 
Enter origin stop: Q
Enter destination stop: P
```
 
#### STEP 5: DECODING
 
```
Decoder 1 (Origin):
Input: Q
Output: O1=0, O2=1 (binary 01)
 
Decoder 2 (Destination):
Input: P
Output: D1=0, D2=0 (binary 00)
```
 
#### STEP 6: SOP EVALUATION PER ROUTE
 
```
Inputs: O1=0, O2=1, D1=0, D2=0
 
X1 = O1'·D1·D2' + O1'·O2'·D1'·D2
   = (1·0·1) + (1·0·1·0)
   = 0 + 0
   = 0 ✗
 
X2 = O1'·D1·D2 + O1'·O2'·D1'·D2
   = (1·0·0) + (1·0·1·0)
   = 0 + 0
   = 0 ✗
 
X3 = O1·O2'·D1' + O1'·O2·D1'·D2'
   = (0·0·1) + (1·1·1·1)
   = 0 + 1
   = 1 ✓
 
X4 = O1·O2·D1' + O1'·O2·D1'·D2'
   = (0·1·1) + (1·1·1·1)
   = 0 + 1
   = 1 ✓
```
 
#### STEP 7: OR GATE
 
```
V = X1 OR X2 OR X3 OR X4
V = 0 OR 0 OR 1 OR 1
V = 1
```
 
#### RESULTS
 
```
Origin      : Central Market [Q → 01]
Destination : City Hall [P → 00]
 
X1 City Hall → Central Market → Robinson's   ✗ NOT VALID
X2 City Hall → Central Market → Airport      ✗ NOT VALID
X3 Robinson's → Central Market → City Hall   ✓ VALID
X4 Airport → Central Market → City Hall      ✓ VALID
 
✓ A valid route exists!
You may board either:
  Route X3: Robinson's Place → Central Market → City Hall
  Route X4: Airport → Central Market → City Hall
```
 

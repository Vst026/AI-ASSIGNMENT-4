
# ============================================================
# CSP PROGRAMMING ASSIGNMENT
# 1. Australia Map Coloring
# 2. Telangana Map Coloring (33 Districts)
# 3. Sudoku Solver
# 4. Cryptarithmetic (SEND + MORE = MONEY)
# ============================================================


# ============================================================
# GENERIC CSP SOLVER
# ============================================================

class CSP:
    def __init__(self, variables, domains, neighbors, constraint):
        self.variables = variables
        self.domains = domains
        self.neighbors = neighbors
        self.constraint = constraint

    def is_consistent(self, var, value, assignment):
        for n in self.neighbors[var]:
            if n in assignment and not self.constraint(var, value, n, assignment[n]):
                return False
        return True

    def select_unassigned_variable(self, assignment):
        unassigned = [v for v in self.variables if v not in assignment]
        return min(unassigned, key=lambda v: len(self.domains[v]))

    def backtrack(self, assignment):
        if len(assignment) == len(self.variables):
            return assignment

        var = self.select_unassigned_variable(assignment)

        for value in self.domains[var]:
            if self.is_consistent(var, value, assignment):
                assignment[var] = value
                result = self.backtrack(assignment)

                if result:
                    return result

                del assignment[var]

        return None

    def solve(self):
        return self.backtrack({})


# ============================================================
# 1. AUSTRALIA MAP COLORING
# ============================================================

def solve_australia():

    print("\n================ AUSTRALIA MAP COLORING ================\n")

    states = ['WA','NT','SA','QLD','NSW','V','T']

    colors = ['Red','Green','Blue']

    domains = {s:colors for s in states}

    neighbors = {
        'WA':['NT','SA'],
        'NT':['WA','SA','QLD'],
        'SA':['WA','NT','QLD','NSW','V'],
        'QLD':['NT','SA','NSW'],
        'NSW':['QLD','SA','V'],
        'V':['SA','NSW'],
        'T':[]
    }

    def constraint(a,va,b,vb):
        return va != vb

    csp = CSP(states,domains,neighbors,constraint)

    solution = csp.solve()

    for s in states:
        print(f"{s} -> {solution[s]}")


# ============================================================
# 2. TELANGANA MAP COLORING
# ============================================================

def solve_telangana():

    print("\n================ TELANGANA MAP COLORING ================\n")

    districts = [
    'Adilabad','Kumuram_Bheem','Mancherial','Nirmal',
    'Nizamabad','Kamareddy','Jagitial','Rajanna_Sircilla',
    'Karimnagar','Peddapalli','Siddipet','Sangareddy',
    'Medak','Jayashankar','Mulugu','Warangal_Urban',
    'Warangal_Rural','Jangaon','Mahbubabad','Bhadradri',
    'Khammam','Suryapet','Nalgonda','Yadadri',
    'Medchal','Hyderabad','Rangareddy','Vikarabad',
    'Nagarkurnool','Mahabubnagar','Wanaparthy',
    'Jogulamba_Gadwal','Narayanpet'
    ]

    colors = ['Red','Green','Blue','Yellow']

    domains = {d:colors for d in districts}

    neighbors = {

    'Adilabad':['Kumuram_Bheem','Mancherial','Nirmal'],
    'Kumuram_Bheem':['Adilabad','Mancherial'],
    'Mancherial':['Adilabad','Kumuram_Bheem','Nirmal','Jagitial','Peddapalli'],
    'Nirmal':['Adilabad','Mancherial','Nizamabad','Kamareddy'],
    'Nizamabad':['Nirmal','Kamareddy','Jagitial'],
    'Kamareddy':['Nizamabad','Nirmal','Sangareddy','Medak'],
    'Jagitial':['Mancherial','Nizamabad','Karimnagar'],
    'Rajanna_Sircilla':['Karimnagar','Siddipet'],
    'Karimnagar':['Jagitial','Rajanna_Sircilla','Siddipet','Peddapalli'],
    'Peddapalli':['Karimnagar','Mancherial'],
    'Siddipet':['Karimnagar','Rajanna_Sircilla','Medak','Jangaon'],
    'Sangareddy':['Kamareddy','Medak','Hyderabad','Rangareddy'],
    'Medak':['Kamareddy','Sangareddy','Siddipet'],
    'Jayashankar':['Mulugu','Warangal_Rural'],
    'Mulugu':['Jayashankar','Warangal_Urban'],
    'Warangal_Urban':['Mulugu','Warangal_Rural','Jangaon'],
    'Warangal_Rural':['Jayashankar','Warangal_Urban','Jangaon'],
    'Jangaon':['Warangal_Rural','Warangal_Urban','Siddipet'],
    'Mahbubabad':['Khammam','Warangal_Rural'],
    'Bhadradri':['Khammam'],
    'Khammam':['Bhadradri','Mahbubabad','Suryapet'],
    'Suryapet':['Khammam','Nalgonda'],
    'Nalgonda':['Suryapet','Yadadri','Rangareddy'],
    'Yadadri':['Nalgonda','Medchal'],
    'Medchal':['Yadadri','Hyderabad'],
    'Hyderabad':['Medchal','Sangareddy','Rangareddy'],
    'Rangareddy':['Hyderabad','Sangareddy','Vikarabad','Nalgonda'],
    'Vikarabad':['Rangareddy','Narayanpet'],
    'Nagarkurnool':['Mahabubnagar','Wanaparthy'],
    'Mahabubnagar':['Nagarkurnool','Wanaparthy','Narayanpet'],
    'Wanaparthy':['Mahabubnagar','Jogulamba_Gadwal'],
    'Jogulamba_Gadwal':['Wanaparthy','Narayanpet'],
    'Narayanpet':['Mahabubnagar','Jogulamba_Gadwal','Vikarabad']
    }

    def constraint(a,va,b,vb):
        return va != vb

    csp = CSP(districts,domains,neighbors,constraint)

    solution = csp.solve()

    for d in districts:
        print(f"{d:25} -> {solution[d]}")


# ============================================================
# 3. SUDOKU SOLVER
# ============================================================

def solve_sudoku(board):

    def find_empty():
        for r in range(9):
            for c in range(9):
                if board[r][c] == 0:
                    return r,c
        return None

    def valid(r,c,n):

        for i in range(9):
            if board[r][i] == n or board[i][c] == n:
                return False

        br = (r//3)*3
        bc = (c//3)*3

        for i in range(3):
            for j in range(3):
                if board[br+i][bc+j] == n:
                    return False

        return True

    def backtrack():

        pos = find_empty()

        if not pos:
            return True

        r,c = pos

        for n in range(1,10):

            if valid(r,c,n):

                board[r][c] = n

                if backtrack():
                    return True

                board[r][c] = 0

        return False

    print("\n================ SUDOKU SOLUTION ================\n")

    backtrack()

    for row in board:
        print(row)


# ============================================================
# 4. CRYPTARITHMETIC
# ============================================================

from itertools import permutations

def solve_crypt():

    print("\n================ SEND + MORE = MONEY ================\n")

    letters = "SENDMORY"

    for p in permutations(range(10),8):

        S,E,N,D,M,O,R,Y = p

        if S == 0 or M == 0:
            continue

        send = S*1000 + E*100 + N*10 + D
        more = M*1000 + O*100 + R*10 + E
        money = M*10000 + O*1000 + N*100 + E*10 + Y

        if send + more == money:

            print(send,"+",more,"=",money)

            print({
            'S':S,'E':E,'N':N,'D':D,
            'M':M,'O':O,'R':R,'Y':Y
            })

            break


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    solve_australia()

    solve_telangana()

    sudoku = [
    [5,3,0,0,7,0,0,0,0],
    [6,0,0,1,9,5,0,0,0],
    [0,9,8,0,0,0,0,6,0],
    [8,0,0,0,6,0,0,0,3],
    [4,0,0,8,0,3,0,0,1],
    [7,0,0,0,2,0,0,0,6],
    [0,6,0,0,0,0,2,8,0],
    [0,0,0,4,1,9,0,0,5],
    [0,0,0,0,8,0,0,7,9]
    ]

    solve_sudoku(sudoku)

    solve_crypt()



import gurobipy as gp


def nbs_house_base(d_b: float, d_s: float):

    model = gp.Model()

    u_b = model.addMVar(1, name="u_b", lb=d_b)
    u_s = model.addMVar(1, name="u_s", lb=d_s)
    p   = model.addMVar(1, name="p")
    obj_expr = (u_b - d_b) * (u_s - d_s)
    
    model.addConstr(u_s == p)
    model.addConstr(u_b == p)
    model.setObjective(obj_expr, sense=gp.GRB.MAXIMIZE)
    
    model.optimize()
    print(f'Utility of buyer is {u_b.X}')
    print(f'Utility of seller is {u_s.X}')
    print(f'Agreed price is  {p.X}')


nbs_house_base(d_b=100000, d_s=200000)

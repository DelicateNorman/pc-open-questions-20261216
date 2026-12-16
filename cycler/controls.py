"""Adversarial controls for the acceptance conditions; no orbit data assumed."""
from flint import arb, arb_mat, ctx
from verify import check_geometry, check_realm, contract
from flow import initial, tube


def reject(fun, *args):
    try:
        fun(*args)
    except (ArithmeticError, ZeroDivisionError):
        return
    raise AssertionError("accepted bad data")


def main():
    ctx.prec=264
    a=arb("-0.515")
    check_realm(a,arb("3.634"))
    for C in ("2.74", "2.75", "3.4", "4"):
        reject(check_realm,a,arb(C))
    reject(check_realm,arb(-9)/8,arb("3.634"))
    reject(check_realm,arb(-1)/2,arb("3.634"))
    # The tube must not enclose a passage through the point mass.
    reject(initial,arb("-0.5"),arb(3))
    reject(initial,arb("-0.515"),arb(100))
    reject(tube,initial(arb("-0.515"),arb(3)),arb(1))
    j=arb_mat([[2,1,0],[0,1,0],[0,0,1]])
    f=arb_mat([[0],[0],[1]])
    contract(f,j,arb(2))
    reject(contract,f,j,arb(1))  # root on boundary
    reject(contract,f,j,arb("0.8"))
    reject(contract,f,arb_mat(3,3),arb(2))
    j[0,0]=arb(2,3)  # the midpoint is invertible; the hull need not be
    reject(contract,f,j,arb(2))
    # Quarter-period vertical matrix [[1,1],[-1/4,3/4]].
    good=list(map(arb,[1,2,3,1,arb("-0.25"),1,arb("0.75")]))
    check_geometry(*good)
    for i in range(3):
        for replacement in (arb(0),arb(-1),arb(1,2)):
            bad=good.copy()
            bad[i]=replacement
            reject(check_geometry,*bad)
    for w in ([1,0,0,1], [1,1,1,2], [1,-.5,1,.5], [1,-.25,1,.8]):
        reject(check_geometry,*good[:3],*map(arb,w))
    print("3 positive controls; 26 rejected tests including gate, realm and vertical checks.")


if __name__=="__main__":
    main()

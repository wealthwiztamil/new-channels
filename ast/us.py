import sys,traceback,re
import fin as FM
from fin import reset,render,T
for n,f,pre in(('us_policy','form','u_'),('us_bill','paper3','u_'),('us_coins','coins','u_'),('fin_form','form','k_')):
    try:
        reset();FM.T=re.sub(r'f_$',pre,T) if T.endswith('f_') else T;x=getattr(FM,f)() or 0;render(n,exp=x)
    except Exception:traceback.print_exc()

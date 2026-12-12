#python worksheet for The Music of Primes
import numpy as py
import math as m

# functions
def basic_gauss(_b,_p,_r):
    # when 7:
    # even numbers = remainder 1
    # odd numbers = remainder = 7

    gaussin_equation = _b**_p % _r
    print(f" gaussin basic:  {_b} to the power of {_p} divide by {_r} = {gaussin_equation}")

    # loop showing basic idea:
    for power in range(1,_p):
        value = _b**power
        remainder = value % _r
        print(f"{_b}^{power} ({value:,}) / {_r} = {remainder}")
    # number patterns
    for base in range(1,_p):
        cycle = [pow(base, power, _r) for power in range(1,_p)]
        print(f"Base {base:2d} : {cycle}")

    # ENIGMA MACHINE - SIDE BAR
    

# main
def main():
    print("======GAUSS========")
    #gaussin
    b = 7 # 7,5,11 - works 3 doesnt# base
    p = 19 # power to raise - odd = 7, even = 1
    r = 12 # 12 clock: base to divide by
    basic_gauss(b,p,r)

# run
main()
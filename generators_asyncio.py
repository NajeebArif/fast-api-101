
alpha_is_beta = "Alpha is, beta"
beta_is_theta = "beta is, theta"
alpha_is_theta = "Hence, Alpha is, theta"

def doh():
    return [alpha_is_beta, beta_is_theta, alpha_is_theta]

def doh2():
    yield alpha_is_beta
    yield beta_is_theta
    yield alpha_is_theta


def print_doh(fn):
    for line in fn():
        print(line)


# print_doh(doh)
# print_doh(doh2)

#########################################################
import time

def q():
    print("This is sentence and i will sleep now for 3 seconds.")
    time.sleep(3)

def a():
    print("timing")

def main():
    q()
    a()

# main()

import asyncio

async def a_q():
    print("This is sentence and i will sleep now for 3 seconds.")
    await asyncio.sleep(3)

async def a_a():
    print("timing")

async def a_main():
    awaitable_gathered = asyncio.gather(a_q(), a_a())
    print(type(awaitable_gathered))
    await awaitable_gathered

asyncio.run(a_main())


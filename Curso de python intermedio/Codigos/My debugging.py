def divisor(num):
    #divisor = []
    #for i in range(1, num + 1):
        #if num % i == 0:
            #divisor.append(i)
    #return divisor

    # Manera con list comprehension
    divisor = [i for i in range(1, num + 1) if num % i == 0]
    return divisor


def run():
    user = input("Hola, cual es tu nombre?: ").capitalize()
    num = int(input(f"{user}, por favor escribe el numero al que determinaras sus divisores: "))
    div = divisor(num)
    print(f"""
    {user}, los divisores de {num} son:

    {str(div)}
    """)


if __name__ == "__main__":
    run()
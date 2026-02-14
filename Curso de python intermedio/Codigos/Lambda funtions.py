def run():
    user = input("Hola, cual es tu nombre?: ").capitalize()
    word = input(f"{user}, por favor escribe una palabra para veirifcar si es un palindromo: ")
    palindrome = lambda word: word == word[::-1]
    print(f"{palindrome} es un palindromo.")


if __name__ == "__main__":
    run()
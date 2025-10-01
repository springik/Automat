from lib.generator import Generator

def run(g):
    print('Vítejte! Vítejte! \nZmáčkněte klávesu \"q\" pro ukončení programu.')
    running = True
    while running:
        if str.lower(input()) != 'q':
            result = g.generate(3)
            print(result)
        else:
            running = False

def main():
    g = Generator([])
    print('Stisknutím 1 souhlasíte s podmínkami užívání a nabyli jste 18 let věku.')
    if input() == '1':
        run(g)
    else:
        print('Tak táhni z mý hospody!')

    exit(0)

if __name__ == '__main__':
    main()
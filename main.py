import pandas as pd
import os

def main():
    with open('template.svg', 'r') as file:
        template = file.read()

    names = pd.read_csv('names.csv')

    for index, name in enumerate(names['Name'].tolist(),1):
        name = name.upper()
        print(f"Processing {name}")
        inv = template.replace('[CHILDSNAME]', name)

        with open(f'svg/{index}.svg', 'w') as file:
            file.write(inv)
            os.system(f'inkscape --export-filename=pdf/{index}.pdf svg/{index}.svg')

    os.system('pdftk pdf/*.pdf cat output invitations_a5.pdf')
    os.system('pdfjam --nup 1x2 --paper a4paper invitations_a5.pdf --outfile invitations_2up_a4.pdf')
    print("Done")


if __name__ == "__main__":
    main()

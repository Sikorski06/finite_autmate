import time
import sys

Q = ["q0", "q1", "q2", "q3"]
Sigma = ["0", "1"]
delta = {
    "q0": {"0": "q1", "1": "q2"},
    "q1": {"0": "q3", "1": "q0"},
    "q2": {"0": "q0", "1": "q3"},
    "q3": {"0": "q1", "1": "q2"},
}
F = "q3"


def przejscie(znak, akt_stan):
    przejscia.append(delta[akt_stan][znak])


def czy_poprawny(tablica):
    if tablica[-1] != F:
        return "Ciag nie zostal zaakceptowany"
    else:
        return "Ciag zostal zaakceptowany"


def sprawdzenie_danych():
    data = input("Podaj ciag znakow skladajacy sie z 0 i 1 lub wpisz 'exit' aby opuscic automat: ")
    if data == "exit":
        return data
    for i in data:
        if i not in Sigma:
            print("Podane dane nie zawieraja sie w alfabecie automatu")
            return sprawdzenie_danych()
    return data


def rysuj_diagram_koncowy(ostatni_stan):
    RED = "\033[41m"      
    YELLOW = "\033[43m"   
    RESET = "\033[0m"

    print("|      |                       |      |")

    q0 = f"{YELLOW}q0{RESET}"

    if ostatni_stan == "q1":
        q1 = f"{RED}q1{RESET}"
    else:
        q1 = "q1"

    print(f"|  {q0}  |  ------------------   |  {q1}  |")
    print("|      |                       |      |")

    for _ in range(18):
        print("   |                               |   ")

    print("|      |                       |      |")

    if ostatni_stan == "q2":
        q2 = f"{RED}q2{RESET}"
    else:
        q2 = "q2"

    if ostatni_stan == "q3":
        q3 = f"{RED}q3{RESET}"
    else:
        q3 = "q3"

    print(f"|  {q2}  |  ------------------   |  {q3}  |")
    print("|      |                       |      |")


dane = sprawdzenie_danych()
while dane != "exit":
    przejscia = ["q0"]
    for i in range(len(dane)):
        przejscie(dane[i], przejscia[-1])
    j = 0
    for i in range(len(przejscia)):
        if przejscia[i] == "q0":
            print("|      |                       |      |")
            print("|  \033[41mq0\033[0m  |  ------------------   |  q1  |")
            print("|      |                       |      |")
            for k in range(18):
                print(f"   |                               |   ")
            print("|      |                       |      |")
            print("|  q2  |  ------------------   |  q3  |")
            print("|      |                       |      |")
            time.sleep(1)
            if i != len(przejscia) - 1:
                for _ in range(24):
                    sys.stdout.write('\033[F')
                    sys.stdout.write('\033[2K')
                sys.stdout.flush()
            if j < len(dane):
                if dane[j] == "0":
                    print("|      |           \033[41m0\033[0m           |      |")
                    print("|  \033[41mq0\033[0m  |  ------------------   |  q1  |")
                    print("|      |                       |      |")
                    for k in range(18):
                        print(f"   |                               |   ")
                    print("|      |                       |      |")
                    print("|  q2  |  ------------------   |  q3  |")
                    print("|      |                       |      |")
                else:
                    print("|      |                       |      |")
                    print("|  \033[41mq0\033[0m  |  ------------------   |  q1  |")
                    print("|      |                       |      |")
                    for k in range(18):
                        if k == 9:
                            print(f" \033[41m1\033[0m |                               |   ")
                        else:
                            print(f"   |                               |   ")
                    print("|      |                       |      |")
                    print("|  q2  |  ------------------   |  q3  |")
                    print("|      |                       |      |")
                time.sleep(1)
                for _ in range(24):
                    sys.stdout.write('\033[F')
                    sys.stdout.write('\033[2K')
                sys.stdout.flush()
                j += 1
        elif przejscia[i] == "q1":
            print("|      |                       |      |")
            print("|  q0  |  ------------------   |  \033[41mq1\033[0m  |")
            print("|      |                       |      |")
            for k in range(18):
                print(f"   |                               |   ")
            print("|      |                       |      |")
            print("|  q2  |  ------------------   |  q3  |")
            print("|      |                       |      |")
            time.sleep(1)
            if i != len(przejscia) - 1:
                for _ in range(24):
                    sys.stdout.write('\033[F')
                    sys.stdout.write('\033[2K')
                sys.stdout.flush()

            if j < len(dane):
                if dane[j] == "1":
                    print("|      |          \033[41m1\033[0m            |      |")
                    print("|  q0  |  ------------------   |  \033[41mq1\033[0m  |")
                    print("|      |                       |      |")
                    for k in range(18):
                        print("   |                               |   ")
                    print("|      |                       |      |")
                    print("|  q2  |  ------------------   |  q3  |")
                    print("|      |                       |      |")
                else:
                    print("|      |                       |      |")
                    print("|  q0  |  ------------------   |  \033[41mq1\033[0m  |")
                    print("|      |                       |      |")
                    for k in range(18):
                        if k == 9:
                            print(f"   |                               | \033[41m0\033[0m ")
                        else:
                            print(f"   |                               |   ")
                    print("|      |                       |      |")
                    print("|  q2  |  ------------------   |  q3  |")
                    print("|      |                       |      |")
                time.sleep(1)
                for _ in range(24):
                    sys.stdout.write('\033[F')
                    sys.stdout.write('\033[2K')
                sys.stdout.flush()
                j += 1
        elif przejscia[i] == "q2":
            print("|      |                       |      |")
            print("|  q0  |  ------------------   |  q1  |")
            print("|      |                       |      |")
            for k in range(18):
                print(f"   |                               |   ")
            print("|      |                       |      |")
            print("|  \033[41mq2\033[0m  |  ------------------   |  q3  |")
            print("|      |                       |      |")
            time.sleep(1)
            if i != len(przejscia) - 1:
                for _ in range(24):
                    sys.stdout.write('\033[F')
                    sys.stdout.write('\033[2K')
                sys.stdout.flush()
            if j < len(dane):
                if dane[j] == "1":
                    print("|      |                       |      |")
                    print("|  q0  |  ------------------   |  q1  |")
                    print("|      |                       |      |")
                    for k in range(18):
                        print("   |                               |   ")
                    print("|      |          \033[41m1\033[0m            |      |")
                    print("|  \033[41mq2\033[0m  |  ------------------   |  q3  |")
                    print("|      |                       |      |")
                else:
                    print("|      |                       |      |")
                    print("|  q0  |  ------------------   |  q1  |")
                    print("|      |                       |      |")
                    for k in range(18):
                        if k == 9:
                            print(f" \033[41m0\033[0m |                               |   ")
                        else:
                            print(f"   |                               |   ")
                    print("|      |                       |      |")
                    print("|  \033[41mq2\033[0m  |  ------------------   |  q3  |")
                    print("|      |                       |      |")
                time.sleep(1)
                for _ in range(24):
                    sys.stdout.write('\033[F')
                    sys.stdout.write('\033[2K')
                sys.stdout.flush()
                j += 1
        elif przejscia[i] == "q3":
            print("|      |                       |      |")
            print("|  q0  |  ------------------   |  q1  |")
            print("|      |                       |      |")
            for k in range(18):
                print(f"   |                               |   ")
            print("|      |                       |      |")
            print("|  q2  |  ------------------   |  \033[41mq3\033[0m  |")
            print("|      |                       |      |")
            time.sleep(1)
            if i != len(przejscia) - 1:
                for _ in range(24):
                    sys.stdout.write('\033[F')
                    sys.stdout.write('\033[2K')
                sys.stdout.flush()
            if j < len(dane):
                if dane[j] == "1":
                    print("|      |                       |      |")
                    print("|  q0  |  ------------------   |  q1  |")
                    print("|      |                       |      |")
                    for k in range(18):
                        print("   |                               |   ")
                    print("|      |          \033[41m1\033[0m            |      |")
                    print("|  q2  |  ------------------   |  \033[41mq3\033[0m  |")
                    print("|      |                       |      |")
                else:
                    print("|      |                       |      |")
                    print("|  q0  |  ------------------   |  q1  |")
                    print("|      |                       |      |")
                    for k in range(18):
                        if k == 9:
                            print(f"  |                               | \033[41m0\033[0m ")
                        else:
                            print(f"   |                               |   ")
                    print("|      |                       |      |")
                    print("|  q2  |  ------------------   |  \033[41mq3\033[0m  |")
                    print("|      |                       |      |")
                time.sleep(1)
                for _ in range(24):
                    sys.stdout.write('\033[F')
                    sys.stdout.write('\033[2K')
                sys.stdout.flush()
                j += 1
    for _ in range(24):
        sys.stdout.write('\033[F')
        sys.stdout.write('\033[2K')
    sys.stdout.flush()

    ostatni = przejscia[-1]
    rysuj_diagram_koncowy(ostatni)
    print("Żółtym kolorem zaznaczony został początkowy stan, a czerwonym końcowy")
    print(czy_poprawny(przejscia))
    dane = sprawdzenie_danych()
print("Dziekuje za skorzystanie z programu")


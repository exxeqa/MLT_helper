from string_structuring import steam_data_struct

def start():
    while True:
        try:
            choose = int(input(f"choose mode\n"
                               f"1.Steam data struct\n"
                               f"2.Exit"))
            if choose == 1:
                steam_data_struct()
                continue
            elif choose == 2:
                break
            else:
                print("choose must be 1 - 2")
                continue
        except ValueError:
            print("Enter a number!")
            continue

start()
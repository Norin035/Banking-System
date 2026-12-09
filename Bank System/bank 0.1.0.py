
is_alert = True

def transfer_in(is_alert):
    while is_alert:
        transfer_in = input("How much do you want to transfer into your account?: ")
        if transfer_in.isdigit():
            transfer_in = int(transfer_in)
            is_alert = False
        else:
            print("input error!, enter a valid number (no commas and symbols allowed)")
            is_alert = False
            is_alert = True
            
    print(f'${transfer_in} has been transfer into your account!')

transfer_in(is_alert)


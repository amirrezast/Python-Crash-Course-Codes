sick_guests = ['Goli', 'Hossein', 'ShirAli', 'omol', 'Azin']
for guest in sick_guests:
    print(f"Hi dear {guest.upper()}\n\tI'm attending a SICKPARTY please pleasure our SICKPARTY with your present")
popped_guest = sick_guests.pop(2)
popped_guest_1 = sick_guests.pop(2)
print(f"\n{popped_guest.upper()}, {popped_guest_1.upper()} can't come to our SICKPARTY")
sick_guests.insert(2, "Najla")
sick_guests.append("Mina")
for guest in sick_guests:
    print(f"\nHi dear {guest.upper()}\n\tI'm attending a SICKPARTY please pleasure our SICKPARTY with your present")
sick_guests.insert(0, "Alireza")
sick_guests.insert(2, 'Hojat')
print(sick_guests)
not_invited_guest = sick_guests.remove("Alireza")
new_guest = ["Alireza", "ShirAli"]
# table won't arrive
for guest in sick_guests:
    print(f"\nHi dear {guest.upper()}\n\tsorry SICKPARTY is canceled duo table missing")
for guest in new_guest:
    print(f"\nHi dear {guest.upper()}\n\tSICKPARTY is canceled\n\tinstead we have a small party including 3 of us")

print("AC/DC Circuit Simulator")
circuit = input("Circuit type? (DC/AC): ").upper()

if circuit == "DC":
    V = float(input("Enter voltage (V): "))
    R = float(input("Enter resistance (Ω): "))
    I = V / R
    P = V * I
    print("DC Current (I) is ",I," A.")
    print("DC Power (P) is ",P," W.")

elif circuit == "AC":
    V = float(input("Enter RMS voltage (V): "))
    R = float(input("Enter resistance (Ω): "))
    L = float(input("Enter inductance (H): "))
    C = float(input("Enter capacitance (F): "))
    f = float(input("Enter frequency (Hz): "))

    
    XL = 2 * math.pi * f * L
    XC = 1 / (2 * math.pi * f * C)

    
    Z = math.sqrt(R**2 + (XL - XC)**2)

    
    I = V / Z
    P = V * I * (R / Z)  # real power

    print("AC Impedance (Z) is " ,Z,"Ω")
    print("AC Current (I) is " ,I,"A")
    print("AC Real Power (P) is ",P,"W")
    print("Inductive Reactance (XL) is ",XL,"Ω")
    print("Capacitive Reactance (XC) is",XC,"Ω")

else:
    print("Invalid choice! Please enter DC or AC.")


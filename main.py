print("#" * 35)
print("--Bienvenido al cajero automatico--")
print("#" * 35)
saldo = 1000
operaciones = int(input("\nCuantas operaciones deseas realizar: "))

for i in range(operaciones):
    print("")
    print("#" * 19)
    print("------MENÚ------")
    print("#" * 19)
    print("")
    print("1: Consultar saldo")
    print("2: Retirar dinero")
    print("3: Depositar dinero")
    print("#" * 19)

    opcion = int(input("\nIngresa que opcion deseas realizar: "))

    if opcion == 1:
        print(f"\nSALDO: ${saldo}")
    elif opcion == 2:
        monto = int(input("\nIngresa dinero a retirar: $"))
        while monto < 0:
            print("\nEl monto no puede ser negativo.")
            monto = int(input("\nIngresa dinero a retirar: $"))
        if monto > saldo:
            print("\nFondos insuficientes")
        else:
            saldo_nuevo = saldo - monto
            print("\nRetiro exitoso.")
            print(f"\nTu nuevo saldo es de: ${saldo_nuevo}")
    elif opcion == 3:
        deposito = int(input("\nIngresa monto a depositar: $"))
        while deposito < 0:
            print("\nEl monto no puede ser negativo")
            deposito = int(input("\nIngresa monto a depositar: $"))       
        saldo_deposito = saldo + deposito
        print(f"\nTu nuevo saldo es: ${saldo_deposito}")
    else:
        print("\nOpcion invalida")
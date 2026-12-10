print("=========================")
print("bienvendo qa mi calculadora pro")
print("=========================")

while True:
    print("")
    print("¿Que operación deseas realizar?")
    print("1.Sumar")
    print("2.Restar")
    print("3:Multiplicación")
    print("4.División")
    print("5.potencia")
    print("6.radicación")
    print("7.salir") 
    print("--------------------------------")

    opción=input("elige una opcioń")

    if opción == "1":
        num1 = input("Ingresa el primer nuúmero")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print("el resultado de la suma:",num1+num2)

    elif opción =="2":
        num1 = input("Ingresa el primer número")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número:")
        num2 = int(num2)
        print("el resultado de la resta es:",num1-num2)

    elif opción =="3":
        num1 = input("Ingresa el primer número") 
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print("el reultado de la mutiplicación es:",num1*num2)

    elif opción =="4":
        num1 = input("Ingresa el primer número")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print("el resultado de la divión es:", num1/num2)

    elif opción =="5":
        num1 = input("Ingresa el primer número")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print("el resultado de la potencia es:",num1**num2)

    elif opción =="6":
        num1 = input("Ingresa el primer número")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print("el resultado de la radicación es:",num1**(1/num2))    
   
    elif opción =="7":         
  
        print("¡Gracias por usar la calculadora!")
        break

else:
    print("opción incorrenta.Intenta nuevamente")


print("=================================") 
print("¡Hasta pronto!")
print("==================================")


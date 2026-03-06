# Money Denomination 

while True:
    print("")
    n2000 = int(input("No of 2000 Notes ? "))
    n500  = int(input("No of 500  Notes ? "))
    n200  = int(input("No of 200  Notes ? "))
    n100  = int(input("No of 100  Notes ? "))
    n50   = int(input("No of 50   Notes ? "))
    n20   = int(input("No of 20   Notes ? "))
    n10   = int(input("No of 10   Notes ? "))

    if (n2000 < 0 or n500 < 0 or n200 < 0 or n100 < 0 or
        n50 < 0 or n20 < 0 or n10 < 0):
        print(" Invalid! Enter positive numbers only!")

    else:
        print("")
        print(" %3s %10s"%(" ","MONEY DENOMINATION"))
        print("=" * 30)
        print("%4d X %9d = %7d" % (2000, n2000, 2000 * n2000))
        print("%4d X %9d = %7d" % (500,  n500,  500  * n500))
        print("%4d X %9d = %7d" % (200,  n200,  200  * n200))
        print("%4d X %9d = %7d" % (100,  n100,  100  * n100))
        print("%4d X %9d = %7d" % (50,   n50,   50   * n50))
        print("%4d X %9d = %7d" % (20,   n20,   20   * n20))
        print("%4d X %9d = %7d" % (10,   n10,   10   * n10))

        total = (2000*n2000 + 500*n500 + 200*n200 +
                 100*n100 + 50*n50 + 20*n20 + 10*n10)

        total_notes = n2000 + n500 + n200 + n100 + n50 + n20 + n10
        highest     = max(2000*n2000, 500*n500, 200*n200,
                          100*n100, 50*n50, 20*n20, 10*n10)

        print("=" * 30)
        print("%-15s  = %7d" % ("Total",         total))
        print("%-15s  = %7d" % ("Total Notes",   total_notes))
        print("%-15s  = %7d" % ("Highest Value", highest))
        print("=" * 30)


    again = input("\nRun again? (Y/N): ")
    if again.upper() == "N":
        print("Thank you! 👋")
        break

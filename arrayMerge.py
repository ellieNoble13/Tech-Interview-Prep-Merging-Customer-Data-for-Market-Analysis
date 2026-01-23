def merge(customerData1, m, customerData2, n):
    ##for customerData1 in range(m):
        ##if not isinstance(customerData1, int):
            ##print("Array Must be Ints!")

    ##for customerData2 in range(n):
        ##if not isinstance(customerData2, int):
            ##print("Array Must be Ints!")

    for i in range(n):
        customerData1[m + i] = customerData2[i]

    customerData1.sort()
    return customerData1
#check if the given number is prime or not
# def prime_number(num):
#     if num<1:
#         return False
#
#     for i in range(2,num):
#         if num%i == 0:
#             return False
#
#     return True
#
#
# num = 13
# print(prime_number(num))

#print all the prime numbers within the given target number
def print_prime_numbers(num):
    for n in range(2,num+1):
        is_prime = True

        for i in range(2,n):
            if n%i == 0:
                is_prime = False
                break

        if is_prime:
            print(n, end=" ")


num = 20
print_prime_numbers(num)


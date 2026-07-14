print("===================================")
print("     MOVIE RECOMMENDATION SYSTEM")
print("===================================")

genre = input("Enter your favorite movie genre: ").lower()

if genre == "action":
    print("Recommended Movies:")
    print("1. Leo")
    print("2. Vikram")
    print("3. Master")
elif genre == "comedy":
    print("Recommended Movies:")
    print("1. Boss Engira Baskaran")
    print("2. OK OK")
    print("3. Kalakalappu")
elif genre == "romance":
    print("Recommended Movies:")
    print("1. 96")
    print("2. Sita Ramam")
    print("3. Thiruchitrambalam")
elif genre == "horror":
    print("Recommended Movies:")
    print("1. Pizza")
    print("2. Demonte Colony")
    print("3. Maya")
elif genre == "thriller":
    print("Recommended Movies:")
    print("1. Ratsasan")
    print("2. Thadam")
    print("3. Dhuruvangal Pathinaaru")
else:
    print("Sorry! No recommendations available for this genre.")

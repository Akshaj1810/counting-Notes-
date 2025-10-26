amount=int(input("Enter the amount:"))


note_1=amount//100
note_2=(amount%100)//50
note_3=((amount%100)%50)//10

print("notes of 100rupee are:",note_1)
print("notes of 50ruppe are:" , note_2)
print("notes of 10rupee are:" , note_3)

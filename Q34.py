nums = [10, 20, 30, 40, 50]
print("List:", nums)
p = int(input("Enter the position starting from 0 of the element to delete:: "))
res = nums.pop(p)
print("Deleted element:", res)
print("Updated list:", nums)

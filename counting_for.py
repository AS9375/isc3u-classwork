print("Type in a message and ill display if fivce times!")

message = input ("Message:")

for name in range (2,21, 2):
    print(f"{name}.{message}")

    # when n loop vairable n is changed to some other name it doess not regognize a value for it. becuase that number is the counting by one from 0 thorugh 5
#  loops run when the number is in that range.
# third number counts by that number
# it will start from zero till that number not including the number coiounging by ones
# all the numbers sartin from three and till not 9 will be printed
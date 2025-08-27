def cal_tip(bill,tip_perc):
    tip = (tip_perc/100)*bill
    return tip
bill_amount = int(input("Enter your bill amount."))
tipperc= int(input("Enter percent of bill you would like to tip the waiter."))
tip_amount = cal_tip(bill_amount,tipperc)
print("You have to give Rs.",tip_amount,"to the waiter.")

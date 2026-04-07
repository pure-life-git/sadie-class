loop_over = False  # this will provide a condition for our while loop
# to run

counter = 0  # this is just a counting variable

while loop_over == False:  # while the loop_over variable remains False...

    if counter == 10:  # if the counting variable is equal to 10

        loop_over = True  # we set the loop condition to true
        # this means the next time we reach the top of the loop
        # it will exit, since the condition is now True
        # instead of False

    elif counter == 5:  # if the counter is 5 instead of 10...

        print("Halfway there!")  # we print a silly message

    else:  # if the counter is neither 5 nor 10
        print(counter)  # we simply print the value of the counter

    counter += 1  # then we increment the counter's value by 1

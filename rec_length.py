def rec_len(string):
        if not string:
            return 0
        else:
            return 1+rec_len(string[1:])


print(rec_len("hello Sreethu"))
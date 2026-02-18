def student_details(**args):
    print(args)
    for i,j in args.items():
        print(i,j)


student_details(name="Arun", age=21, course="BCA")

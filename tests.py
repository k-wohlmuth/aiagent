from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file


def main():
    print("Result for main.py:")
    print(run_python_file("calculator", "main.py"))

    print("\nResult for main.py, [3 + 5]")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))

    print("\nResult for tests.py")
    print(run_python_file("calculator", "tests.py"))

    print("Result for ../main.py")
    print(run_python_file("calculator", "../main.py"))

    print("\nResult for nonexistent.py")
    print(run_python_file("calculator", "nonexistent.py"))

    #print("Result for lorem.txt:")
    #print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

    #print("\nResult for pkg/morelorem.txt")
    #print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

    #print("\nResult for '/tmp/tmp.txt':")
    #print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

    #print("Result for main.py:")
    #print(f'{get_file_content("calculator", "main.py")}')

    #print("\nResult for pkg/calculator.py:")
    #print(f"{get_file_content('calculator', 'pkg/calculator.py')}")

    #print("\nResult for '/bin/cat':")
    #print(f"{get_file_content('calculator', '/bin/cat')}")

    #print("\nResult for 'pkg/does_not_exist.py:")
    #print(f"{get_file_content('calculator', 'pkg/does_not_exist.py')}")


    #print("Result for current directory:")
    #print(f"{get_files_info('calculator', '.')}")

    #print("\nResult for 'pkg' directory:")
    #print(f"{get_files_info('calculator', 'pkg')}")

    #print("\nResult for '/bin' directory:")
    #print(f"{get_files_info('calculator', '/bin')}")

    #print("\nResult for '../' directory:")
    #print(f"{get_files_info('calculator', '../')}")

if __name__ == "__main__":
    main()

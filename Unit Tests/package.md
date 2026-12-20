To test multiple test funtions at once we use pytest.

Package is a python module or multiple module that are organized inside of a folder and the file __init__.py is an visual indicator for python that the folder is a package.Structure:

my_testpackage/
    __init__.py
    helper.py
    test_helper.py
    giver.py
    test_giver.py

In terminal if we use pytest my_testpackage it will throughtout the folder for every posibble test functions in it.By default it will not go into subfolders but if we add -r a flag in terminal like pytest my_testpackage/ we can explore it. If we want to run only some test files we can use pytest my_testpackage/test_giver.py .
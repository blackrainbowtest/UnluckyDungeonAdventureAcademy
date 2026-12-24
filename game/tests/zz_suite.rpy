# Start() требует контекста главного меню. Изолируем также тесты, меняющие store без Start().
testsuite global:
    after testcase:
        run Function(renpy.full_restart, save=False)
        pause until screen "main_menu"

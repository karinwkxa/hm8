def checker(*exc_types):
    def decorator(function):
        def wrapper(*args, **kwargs):
            try:
                result = function(*args, **kwargs)
            except exc_types as exc:
                print(f"Помилка: {exc}")
            except Exception as exc:
                print(f"Невідома помилка: {exc}")
            else:
                print(f"Результат: {result}")
                return result
            finally:
                print("Завершення обчислення\n")
        return wrapper
    return decorator


@checker(NameError, TypeError, SyntaxError, ZeroDivisionError)
def calculate(expression):
    return eval(expression)


calculate("2+2")
calculate("10/2")
calculate("10/0")
calculate("2+abc")
calculate("hello")
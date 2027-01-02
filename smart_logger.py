def logger(func):
    def wrapper(*args):
        print(f"Function {func.__name__} called with args: {args}")
        
        return func(*args)
    
    return wrapper


@logger
def process_data(*args):
    result = list(filter(lambda x: x > 10, args))
    return result


output = process_data(5, 12, 8, 20)

print(output)
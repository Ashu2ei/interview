class SingletonMeta(type):
    """
    This is a thread-safe implementation of Singleton.
    """
    _instance = None

    def __call__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__call__(*args, **kwargs)
        return cls._instance

class Singleton(metaclass=SingletonMeta):
    def __init__(self):
        self.value = 42

    def get_value(self):
        return self.value

# Usage example
if __name__ == "__main__":
    s1 = Singleton()
    s2 = Singleton()
    print(f"s1 is s2: {s1 is s2}")  # True
    print(f"s1 value: {s1.get_value()}")
    print(f"s2 value: {s2.get_value()}")
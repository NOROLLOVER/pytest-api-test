class Context:
    _var = {}

    @classmethod
    def set(cls, key, value):
        cls._var[key] = value
        
    @classmethod
    def get(cls, key, default=None):
        return cls._var.get(key, default)

    @classmethod
    def all(cls):
        return cls._var


if __name__ == "__main__":
    Context.set("name", "张三")
    print(Context.get("name"))
    print(Context.all())
    Context.set("name", "李四")
    print(Context.get("name"))
    print(Context.all())

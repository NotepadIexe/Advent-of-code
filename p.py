class Program:
    instance = None

    def __new__(cls):
        if cls.isinstance is None:
            cls.instance = super().__new__(cls)
        return cls.instance


# Stores all registered preprocessing steps
REGISTRY={}


def register_step(name: str,params=(), required=()):
    def decorator(func): 
        REGISTRY[name] = {
            "func": func,
            "params": set(params),
            "required": set(required)
        }
        return func

    return decorator 



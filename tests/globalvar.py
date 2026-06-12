
#!/usr/bin/python
# -*- coding: utf-8 -*-

def init_global_values():
    global _global_dict
    _global_dict = {}

def set_global_value(name, value):
    _global_dict[name] = value

def get_global_value(name, defValue=None):
    try:
        return _global_dict[name]
    except KeyError:
        return defValue
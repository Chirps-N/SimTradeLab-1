
def api_decorator(name):  # 装饰器工厂函数接收name
    def decorator(func):
        def wrapper(engine, *args, **kwargs):  # 明确engine参数
            try:
                result = func(engine, *args, **kwargs)
                if name == "get_research_path" and not isinstance(result, str):
                    log.warning(f"get_research_path返回非字符串类型: {type(result)}")
                    return "./"
                return result
            except Exception as e:
                log.warning(f"API {name}调用失败: {e}")
                if name == "get_research_path":
                    return "./"
                raise
        return wrapper
    return decorator

# 使用示例
@api_decorator(name="get_research_path")
def get_research_path(engine):
    return engine.research_path
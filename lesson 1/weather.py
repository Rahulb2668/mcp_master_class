from mcp.server import MCPServer

mcp = MCPServer("Weather")


@mcp.tool()
def get_weather(location:str) ->str:
    """
    Gets the weather given a location
    Args:
        location: location  can be city , country, state etc...
    """

    return "The Weather is hot and dry"



if __name__ == "__main__":
    mcp.run()
def parse_input(user_input):
    """
    Splits user input into command and arguments.
    Returns (command, *args). For empty input returns ("",).
    """
    
    parts = user_input.split()
    if not parts:
        return ("",)
    
    cmd, *args = parts
    cmd = cmd.strip().lower()
    return cmd, *args
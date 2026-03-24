import subprocess

def run_shell_command(command):
    try:
        # Use subprocess to run the provided shell command
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        output = result.stdout
        error = result.stderr

        # Print the output and any errors
        print("Command Output:")
        print(output)

        # if error, print the error
        if error:
            print("Errors:")
            print(error)

    except Exception as e:
        print(f"An error occurred: {e}")

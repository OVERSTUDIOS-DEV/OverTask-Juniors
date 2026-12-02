from scripts.data_loader import initialize_the_data
from scripts.initializer import initialize_app

# Initialize the application and handle any exceptions that may occur during initialization
try:
    # Initialize the data
    initialize_the_data()
    
except Exception as exception:
    print(f"Error initializing the application: {exception}")
    
else:
    # Initialize and configure the application
    main_app = initialize_app()
    
# Start the application
if __name__ == "__main__":
    main_app.mainloop()
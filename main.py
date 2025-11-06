from website import create_app

app=create_app()

if __name__=='__main__':
    app.run(debug=True,port=5000) ## Starts the Flask server in debug mode (auto-reloads code and shows detailed errors)
    
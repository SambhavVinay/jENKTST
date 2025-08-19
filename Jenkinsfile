pipeline
{
    agent any
    stages{
        stage('Clone')
        {
            steps{
                echo 'Cloning repo....'
                git branch:'master', url:'https://github.com/SambhavVinay/jENKTST'
            }
        }
        stage('Build')
        {
            steps{
                echo 'building....'
            }
        }
        stage('Flask Run')
        {
            steps{
                echo 'Starting FLask....'
                bat '''
                    start /B python app.py
                    ping 127.0.0.1 -n 5 >nul
                '''
            }
        }
        stage('Automated upload Test')
        {
            steps{
                echo 'Curl Testing....'
                bat '''
                    curl -X POST http://127.0.0.1:5000/upload
                    -F "file@C:/Users/Admin/OneDrive/Pictures/Camera Roll/WIN_20250424_14_16_31_Pro.jpg" ^
                '''
                echo 'Uploaded pic successfully!'
            }
        }
    }
}
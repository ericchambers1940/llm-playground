// Sample Jenkinsfile for interacting with Ollama API
pipeline {
    agent any

    environment {
        OLLAMA_URL = 'http://docker.internal'
        MODEL_NAME = 'qwen2.5-coder:7b'
    }

    stages {
        stage('Check Ollama Connection') {
            steps {
                sh 'curl -s http://docker.internal'
            }
        }

        stage('Run LLM Inference') {
            steps {
                script {
                    def response = sh(
                        script: """
                            curl -s -X POST ${OLLAMA_URL} \
                            -H "Content-Type: application/json" \
                            -d '{
                                "model": "${MODEL_NAME}",
                                "prompt": "Review this Ansible task for idempotency: - shell: echo hello > /tmp/test.txt",
                                "stream": false
                            }'
                        """,
                        returnStdout: true
                    ).trim()
                    
                    echo "Ollama Response: ${response}"
                }
            }
        }
    }
}

// Sample Jenkinsfile for interacting with Ollama API
pipeline {
    agent any

    environment {
        // Use Docker Desktop's host gateway to reach Ollama running on the host
        OLLAMA_URL = 'http://host.docker.internal:11434'
        MODEL_NAME = 'qwen2.5-coder:7b'
    }

    stages {
        stage('Check Ollama Connection') {
            steps {
                // Verify Ollama API is reachable and returns the model list
                sh "curl -s ${OLLAMA_URL}/api/tags"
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

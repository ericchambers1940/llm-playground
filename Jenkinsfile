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

        stage('Load Playbook') {
            steps {
                script {
                    // Read the playbook as plain text and expose it via an env var
                    env.PLAYBOOK_FILE = readFile('playbooks/sample_playbook.yml')
                }
            }
        }

        stage('Run LLM Inference') {
            steps {
                script {
                    def response = sh(
                        script: """
                            curl -s -X POST "${OLLAMA_URL}/api/chat" \
                            -H "Content-Type: application/json" \
                            -d '{
                                "model": "${MODEL_NAME}",
                                "prompt": "Review this Ansible playbook for idempotency and provide feedback: ${PLAYBOOK_FILE}",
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

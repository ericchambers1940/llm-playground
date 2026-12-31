// Sample Jenkinsfile for interacting with Ollama API
pipeline {
    agent any

    environment {
        // Use Docker Desktop's host gateway to reach Ollama running on the host
        OLLAMA_URL = 'http://host.docker.internal:11434'
        MODEL_NAME = 'gpt-oss:20b'        
    }

    stages {

        stage('CleanWS') {
            steps {
                cleanWs()
            }
        }

        stage('Check Ollama Connection') {
            steps {
                // Verify Ollama API is reachable and returns the model list
                sh "curl ${OLLAMA_URL}/api/tags"
            }
        }

        stage('AI Playbook Review') {
            steps {
                sh '''
                    # Build the JSON payload using jq
                    jq -cn \
                      --arg model "$MODEL_NAME" \
                      --rawfile playbook 'playbooks/sample_playbook.yml' \
                      '{
                        "model": $model,
                        "stream": false,
                        "options": { "temperature": 0.1, "num_ctx": 8192 },
                        "messages": [
                          {
                            "role": "system",
                            "content": "You are a senior DevOps engineer. Review the provided Ansible playbook for idempotency, hardcoded secrets, blast radius, and deprecated modules. Be concise."
                          },
                          {
                            "role": "user",
                            "content": $playbook
                          }
                        ]
                      }' > payload.json
        
                    # Call Ollama /api/chat
                    curl -s -X POST "$OLLAMA_URL/api/chat" \
                      -H "Content-Type: application/json" \
                      -d @payload.json | jq -r '.message.content'
                '''
            }
        }
    }
}

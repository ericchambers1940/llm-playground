// Sample Jenkinsfile for interacting with Ollama API
pipeline {
    agent any

    environment {
        // Use Docker Desktop's host gateway to reach Ollama running on the host
        OLLAMA_URL = 'http://host.docker.internal:11434'
    }

    stages {
        stage('Check Ollama Connection') {
            steps {
                // Verify Ollama API is reachable and returns the model list
                sh "curl ${OLLAMA_URL}/api/tags"
            }
        }

        stage('AI Playbook Review') {
            steps {
                catchError(buildResult: 'SUCCESS', stageResult: 'UNSTABLE') {
                    sh "python3 scripts/review_ansible.py playbooks/sample_playbook.yml
"
                }
            }
        }
    }
}

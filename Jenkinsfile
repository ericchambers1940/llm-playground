// Sample Jenkinsfile for interacting with Ollama API
pipeline {
    agent any

    stages {
        stage('Check Ollama Connection') {
            steps {
                // Verify Ollama API is reachable and returns the model list
                sh "curl -s ${OLLAMA_URL}/api/tags"
            }
        }

        stage('AI Playbook Review') {
            steps {
                catchError(buildResult: 'SUCCESS', stageResult: 'UNSTABLE') {
                    sh "python3 scripts/review_ansible.py playbooks/sample_playbook.yml"
                }
            }
        }
    }
}

pipeline {
    agent any

    parameters {
        string(name: 'REPO_URL', defaultValue: 'https://github.com/bimbimbumbum/cicd-demo-app.git', description: 'Git repository URL')
        string(name: 'GIT_BRANCH', defaultValue: 'lab9', description: 'Branch to build')
        string(name: 'APP_VERSION', defaultValue: '1.0.0', description: 'Version to build & push')
        choice(name: 'ACTION', choices: ['build_and_push', 'deploy_staging', 'promote_to_prod', 'redeploy_version'], description: 'Pipeline action')
        string(name: 'TARGET_VERSION', defaultValue: '1.0.0', description: 'Version to deploy/promote/redeploy')
    }

    environment {
        REGISTRY = '127.0.0.1:5000'
        IMAGE_NAME = 'student-app'
        STAGING_CONTAINER = 'student-app-staging'
        PROD_CONTAINER = 'student-app-prod'
        STAGING_PORT = '18081'
        PROD_PORT = '18080'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout([$class: 'GitSCM',
                    branches: [[name: "*/${params.GIT_BRANCH}"]],
                    userRemoteConfigs: [[url: "${params.REPO_URL}"]]
                ])
                script {
                    def sha = sh(returnStdout: true, script: 'git rev-parse HEAD').trim()
                    echo "Branch: ${params.GIT_BRANCH}, SHA: ${sha}"
                }
            }
        }

        stage('Build and Push') {
            when { expression { return params.ACTION == 'build_and_push' } }
            steps {
                script {
                    def fullImage = "${env.REGISTRY}/${env.IMAGE_NAME}:${params.APP_VERSION}"
                    sh "docker build -t ${env.IMAGE_NAME}:${params.APP_VERSION} ."
                    sh "docker tag ${env.IMAGE_NAME}:${params.APP_VERSION} ${fullImage}"
                    sh "docker push ${fullImage}"
                    echo "Pushed ${fullImage}"
                }
            }
        }

        stage('Deploy Staging') {
            when { expression { return params.ACTION == 'deploy_staging' } }
            steps {
                script {
                    def fullImage = "${env.REGISTRY}/${env.IMAGE_NAME}:${params.TARGET_VERSION}"
                    sh """
                        ansible-playbook ansible/deploy.yml \
                          --extra-vars "image=${fullImage} app_port=${env.STAGING_PORT} container_name=${env.STAGING_CONTAINER} version=${params.TARGET_VERSION}"
                    """
                }
            }
        }

        stage('Promote to Prod') {
            when { expression { return params.ACTION == 'promote_to_prod' } }
            steps {
                script {
                    // Ключевой момент: берём тот же тег из Registry, НЕ пересобираем
                    def fullImage = "${env.REGISTRY}/${env.IMAGE_NAME}:${params.TARGET_VERSION}"
                    sh """
                        ansible-playbook ansible/deploy.yml \
                          --extra-vars "image=${fullImage} app_port=${env.PROD_PORT} container_name=${env.PROD_CONTAINER} version=${params.TARGET_VERSION}"
                    """
                }
            }
        }

        stage('Redeploy Version') {
            when { expression { return params.ACTION == 'redeploy_version' } }
            steps {
                script {
                    // Повторное развёртывание ранее выпущенной версии (rollback/redeploy)
                    def fullImage = "${env.REGISTRY}/${env.IMAGE_NAME}:${params.TARGET_VERSION}"
                    sh """
                        ansible-playbook ansible/deploy.yml \
                          --extra-vars "image=${fullImage} app_port=${env.PROD_PORT} container_name=${env.PROD_CONTAINER} version=${params.TARGET_VERSION}"
                    """
                }
            }
        }
    }

    post {
        success {
            echo "Pipeline SUCCESS: ACTION=${params.ACTION}, VERSION=${params.TARGET_VERSION}"
        }
        failure {
            echo "Pipeline FAILURE: ACTION=${params.ACTION}, VERSION=${params.TARGET_VERSION}"
        }
        always {
            echo "Finished: ${currentBuild.currentResult}"
        }
    }
}

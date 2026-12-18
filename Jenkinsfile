pipeline {
    agent any
    parameters {
        string(name: 'REPO_URL', defaultValue: 'https://github.com/bimbimbumbum/cicd-demo-app.git', description: 'Git repository URL')
        string(name: 'GIT_BRANCH', defaultValue: 'master', description: 'Branch to build')
        booleanParam(name: 'RUN_TESTS', defaultValue: true, description: 'Run unit tests?')
    }
    stages {
        stage('Checkout') {
            steps {
                checkout([$class: 'GitSCM', branches: [[name: "*/${params.GIT_BRANCH}"]], userRemoteConfigs: [[url: "${params.REPO_URL}"]]
                ])
                script {
                    def commitSha = sh(returnStdout: true, script: 'git rev-parse HEAD').trim()
                    echo "Branch: ${params.GIT_BRANCH}"
                    echo "Commit SHA: ${commitSha}"
                }
            }
        }
        stage('Validate') {
            steps {
                script {
                    def missing = []
                    if (!fileExists('README.md')) missing.add('README.md')
                    if (!fileExists('requirements.txt')) missing.add('requirements.txt')
                    if (!fileExists('src')) missing.add('src/')
                    if (!fileExists('tests')) missing.add('tests/')           
                    if (missing.size() > 0) {
                        error "Отсутствуют обязательные файлы/папки: ${missing.join(', ')}"
                    }
                    echo "Структура проекта в порядке."
                }
            }
        }
        stage('Test') {
            when {
                expression { return params.RUN_TESTS }
            }
            steps {
                sh 'python3 -m unittest discover -s tests -v'
            }
        }
        stage('Build') {
            steps {
                script {
                    def commitSha = sh(returnStdout: true, script: 'git rev-parse HEAD').trim()
                    writeFile file: 'build-info.txt', text: "Build Number: ${env.BUILD_NUMBER}\nCommit SHA: ${commitSha}\n"
                }
           
pipeline {
    agent any

    parameters {
        string(name: 'REPO_URL', defaultValue: 'https://github.com/bimbimbumbum/cicd-demo-app.git', description: 'Git repo URL')
        string(name: 'GIT_BRANCH', defaultValue: 'master', description: 'Branch')
        booleanParam(name: 'RUN_TESTS', defaultValue: true, description: 'Run tests')
        booleanParam(name: 'DEPLOY', defaultValue: false, description: 'Deploy container')
        string(name: 'APP_PORT', defaultValue: '18080', description: 'Host port')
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
                    echo "Branch: ${params.GIT_BRANCH}"
                    echo "Commit SHA: ${sha}"
                    echo "BUILD_NUMBER: ${env.BUILD_NUMBER}"
                }
            }
        }

        stage('Validate') {
            steps {
                script {
                    if (!params.REPO_URL?.trim() || !params.GIT_BRANCH?.trim()) {
                        error "REPO_URL и GIT_BRANCH не должны быть пустыми"
                    }
                    if (!(params.APP_PORT ==~ /^\d+$/)) {
                        error "APP_PORT должен быть числом"
                    }
                    def port = params.APP_PORT.toInteger()
                    if (port < 1024 || port > 65535) {
                        error "APP_PORT должен быть в диапазоне 1024-65535"
                    }
                    if (params.DEPLOY && !params.RUN_TESTS) {
                        error "Нельзя деплоить с выключенными тестами (DEPLOY=true при RUN_TESTS=false)"
                    }
                    ['README.md', 'requirements.txt', 'Dockerfile', 'src', 'tests', 'ansible/deploy.yml'].each { f ->
                        if (!fileExists(f)) error "Отсутствует обязательный файл: ${f}"
                    }
                    echo "Валидация пройдена"
                }
            }
        }

        stage('Lint') {
            steps {
                sh 'python3 -m pip install --user flake8 || true'
                sh 'python3 -m flake8 src tests'
            }
        }

        stage('Test') {
            when { expression { return params.RUN_TESTS } }
            steps {
                sh 'python3 -m pip install --user coverage || true'
                sh 'python3 -m coverage run -m unittest discover -s tests'
                sh 'python3 -m coverage xml -o coverage.xml'
            }
        }

        stage('Build Image') {
            steps {
                script {
                    def sha = sh(returnStdout: true, script: 'git rev-parse HEAD').trim()
                    def shortSha = sha.take(7)
                    def imageTag = "student-app:${env.BUILD_NUMBER}-${shortSha}"
                    sh "docker build -t ${imageTag} ."
                    writeFile file: 'build-info.txt', text: "Branch: ${params.GIT_BRANCH}\nSHA: ${sha}\nBUILD_NUMBER: ${env.BUILD_NUMBER}\nImage: ${imageTag}\nPort: ${params.APP_PORT}\n"
                }
            }
        }

        stage('Deploy') {
            when { expression { return params.DEPLOY } }
            steps {
                script {
                    def sha = sh(returnStdout: true, script: 'git rev-parse HEAD').trim()
                    def shortSha = sha.take(7)
                    def imageTag = "student-app:${env.BUILD_NUMBER}-${shortSha}"
                    sh "ansible-playbook ansible/deploy.yml --extra-vars 'image=${imageTag} port=${params.APP_PORT}'"
                }
            }
        }

        stage('Verify') {
            when { expression { return params.DEPLOY } }
            steps {
                sh "curl --fail http://127.0.0.1:${params.APP_PORT}/health"
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'build-info.txt, coverage.xml', allowEmptyArchive: true
            echo "Pipeline finished with status: ${currentBuild.currentResult}"
        }
        success { echo 'SUCCESS' }
        failure { echo 'FAILURE' }
    }
}

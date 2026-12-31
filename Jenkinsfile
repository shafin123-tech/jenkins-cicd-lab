
pipeline {
    agent {
        label 'python'
    }

    triggers {
        pollSCM('H/2 * * * *')
    }

    parameters {
    booleanParam(
        name: 'PUBLISH_IMAGE',
        defaultValue: true,
        description: 'Publish Docker image to GHCR'
    )
}

    stages {
        stage('Verify Agent') {
            steps {
                sh 'echo "Hello from Jenkins Agent!"'
                sh 'hostname'
                sh 'pwd'
            }
        }

       stage('Verify Build Environment') {
            steps {
                sh 'hostname'
                sh 'whoami'
                sh 'pwd'
                sh 'which python3'
                sh 'python3 --version'
                sh 'pip3 --version'
                sh 'echo $PATH'
                sh 'echo $BUILD_NUMBER'
                sh 'echo $WORKSPACE'
            }
        }

        stage('Prepare Environment') {
            steps {
                sh 'python3 -m venv --clear .venv'
                sh '.venv/bin/python --version'
                sh '.venv/bin/pip --version'
            }
        }


        stage('Install Dependencies') {
            steps {
                sh '.venv/bin/python -m pip install -r requirements-dev.txt'
                sh '.venv/bin/python -m pip check'
            }
        }

        stage('Run Tests') {
            steps {
                sh 'rm -f test-results.xml'
                sh '.venv/bin/python -m pytest -v --junitxml=test-results.xml'
            }
            post {
                always {
                    junit 'test-results.xml'
                }
            }
        }

        
        stage('Generate Build Version') {
            steps {
                script {
                    env.APP_VERSION = sh(
                        script: 'python3 scripts/generate_version.py',
                        returnStdout: true
                    ).trim()

                    echo "Application version: ${env.APP_VERSION}"
                }
            }
            
        }

        stage('Generate Build Metadata') {
            steps {
                sh 'python3 scripts/generate_build_info.py'
                sh 'cat build_info.json'

                archiveArtifacts artifacts: 'build_info.json',
                                fingerprint: true
            }
        }


        stage('Package Artifact') {
            steps {
                sh 'python3 scripts/package_artifact.py'

                archiveArtifacts artifacts: "dist/jenkins-cicd-lab-${env.APP_VERSION}.tar.gz",
                                fingerprint: true
            }
        }

       stage('Generate and Verify Checksum') {
            steps {
                script {
                    def artifact = "dist/jenkins-cicd-lab-${env.APP_VERSION}.tar.gz"

                    sh "python3 scripts/generate_checksum.py --file '${artifact}'"

                    sh "python3 scripts/verify_checksum.py --file '${artifact}'"

                    archiveArtifacts artifacts: "${artifact}.sha256",
                                    fingerprint: true
                }
            }
    }

        stage('Build Docker Image') {
            steps {
                sh "docker build -t jenkins-cicd-lab:${env.APP_VERSION} ."
            }
        }


        
        stage('Publish Docker Image') {

             when {
                expression {
                    return params.PUBLISH_IMAGE
                }
                    }

            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'ghcr-credentials',
                        usernameVariable: 'GHCR_USERNAME',
                        passwordVariable: 'GHCR_TOKEN'
                    )
                ]) {
                    sh '''
                        set +x

                        export DOCKER_CONFIG=$(mktemp -d)
                        trap 'docker logout ghcr.io >/dev/null 2>&1 || true; rm -rf "$DOCKER_CONFIG"' EXIT

                        IMAGE="jenkins-cicd-lab:$APP_VERSION"
                        REGISTRY_IMAGE="ghcr.io/shafin123-tech/$IMAGE"

                        echo "$GHCR_TOKEN" | docker login ghcr.io \
                            -u "$GHCR_USERNAME" --password-stdin

                        docker tag "$IMAGE" "$REGISTRY_IMAGE"

                        docker push "$REGISTRY_IMAGE"
                    '''
                }
            }
        }


  } // closes stages
} //
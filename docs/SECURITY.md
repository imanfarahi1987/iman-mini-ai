# Security and privacy

Version 0.2.1 loads its own packaged atlas, icon and animation manifest. Explicit startup enable/disable actions write or remove one per-user startup entry. Cursor position is sampled only in the optional gaze mode, stays in process memory and is discarded.

The optional activity mode checks aggregate CPU and, on Windows, the newest System log error record ID. Samples stay in process memory. The app has no inference, telemetry, microphone capture, personal-file scanner, or network client. Installing its dependencies downloads packages through pip. Runtime and dependency installation have different network behavior.

Future features require visible, specific authorization before collecting, processing or sending personal files, audio, organizational data or credentials. AegisSOC AI and AegisVirt integrations will have separate scoped permissions. Sending a message to an online model must show the selected provider and potential cost first.

The local Ollama API normally listens on localhost and local calls do not require authentication. A local endpoint can also route to cloud models. The future adapter must validate the selected model and local/cloud mode before claiming offline operation. It must keep the endpoint on loopback by default, avoid logging prompts and require explicit approval before using a remote endpoint.

Model output is untrusted input. Future tool actions must validate their parameters and require the user's authorization for external sends or changes. Secrets must stay in OS credential storage and outside prompts, logs, exports and Git.

Dependency and artwork review will be repeated before a public release. Native binaries need reproducible builds, integrity metadata and platform acceptance testing. Cloud API rates and local model licenses will be reviewed at feature implementation time.

Report security issues privately to the project owner until a public reporting channel has been established.

Official references  
[Ollama authentication](https://docs.ollama.com/api/authentication)  
[Ollama local FAQ](https://docs.ollama.com/faq)

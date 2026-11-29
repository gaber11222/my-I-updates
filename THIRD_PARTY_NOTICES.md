# Third-party notices for my I 5.1

## EyeTrax feature-representation attribution

The EyeTrax project is MIT-licensed (upstream: https://github.com/ck-zhang/EyeTrax). The my I 4.9 EyeTrax-style landmark feature module is a separate implementation using MediaPipe face/eye landmark coordinates and a per-user regression model. It does not vendor the EyeTrax package or any EyeTrax trained weights.

EyeTrax: https://github.com/ck-zhang/EyeTrax

MIT License

Copyright (c) 2024 ck-zhang

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## WebEyeTrack

WebEyeTrack source code is MIT-licensed:
https://github.com/RedForestAI/WebEyeTrack

my I only contains a small optional adapter that imports an independently installed WebEyeTrack package; the package source, model weights and TensorFlow runtime are not included in this release.

## Eyeware Beam

The Eyeware Beam app and SDK are proprietary vendor components. They are not included or redistributed by my I. Install them separately and accept the vendor's terms before enabling the provider.

## GazeTorch

The GazeTorch model card checked for this release is tagged CC BY-NC-ND 4.0 (upstream model: https://huggingface.co/7thChord/GazeTorch). They are not included, modified, fine-tuned or redistributed in my I. The repository snapshot checked for this release did not provide a separate code license file.

## EyeGestures

EyeGestures is distributed under GNU GPL version 3 (upstream: https://github.com/NativeSensors/EyeGestures). This release does not vendor or embed its source code. The optional localhost UDP interface can accept gaze coordinates from a separate copy that the user has independently installed and configured.

## Existing model assets

The existing ETH-XGaze, MPIIGaze and MPIIFaceGaze model-loading support remains as in earlier my I releases. Their weights are downloaded/configured via the existing appearance-model path, and their use remains subject to the respective upstream dataset and weight terms documented by those sources.

\n## PTGaze pretrained gaze-vision weights\n\nThe pretrained ETH-XGaze, MPIIGaze and MPIIFaceGaze Safetensors checkpoints are fetched from the hysts Hugging Face model repositories and are verified by SHA-256 before use. The model cards identify the author's model files as MIT, but they also disclose research-dataset restrictions and uncertainty about downstream weight rights. Do not assume the pretrained weights are cleared for commercial use or redistribution; anyone intending such use must review the current model cards and dataset terms. The app does not bundle the weight files in its release archive.\n\n- https://huggingface.co/hysts/ptgaze-eth-xgaze-resnet18\n- https://huggingface.co/hysts/ptgaze-mpiifacegaze-resnet-simple\n- https://huggingface.co/hysts/ptgaze-mpiigaze-resnet-preact\n

## WebEyeTrack / BlazeGaze Core ML model

The included compiled Core ML BlazeGaze model bundle was obtained from the
AACTools/MacGaze v0.1.0-assets release. The MacGaze README identifies this
asset as a conversion of the RedForestAI/WebEyeTrack BlazeGaze model and lists
the model asset as MIT-licensed. WebEyeTrack's source and model are MIT-licensed.
The adapter and the independent RBF calibration in myi are separate Python
implementations; no MacGaze Swift source is copied into my I.

Sources:
- https://github.com/AACTools/MacGaze/releases/tag/v0.1.0-assets
- https://github.com/AACTools/MacGaze
- https://github.com/RedForestAI/WebEyeTrack

Copyright (c) 2025 Eduardo Davalos, Yike Zhang, Amanda Goodwin, Gautam Biswas

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

Upstream: https://github.com/RedForestAI/WebEyeTrack

## 3D hand reconstruction runtime (5.3)

The optional 3D hand controller uses the following separately installed upstream packages. They are installed as Python packages in the app environment; their model assets are downloaded to the user's local cache and are not included in the my I update archive.

- fasthamer source: MIT License, upstream https://github.com/VimalMollyn/fasterhamer
- fasthands source: MIT License, upstream https://github.com/VimalMollyn/Mediapipe-Hands-PyTorch-CoreML
- The fasthands detection / landmark weights are derived from Google's MediaPipe hand landmarker assets, Apache License 2.0, https://github.com/google-ai-edge/mediapipe
- SOMA-X hand identity assets: Apache License 2.0, https://github.com/NVlabs/SOMA-X
- HaMeR model checkpoint: downloaded by fasthamer from its upstream asset source. The fasthamer README describes this checkpoint as HaMeR-derived and notes that MANO model assets have separate licensing. my I does not redistribute the checkpoint; use is subject to the current upstream HaMeR checkpoint and dataset conditions. See https://github.com/geopavlakos/hamer and https://geopavlakos.github.io/hamer/
- MANO model files are not used or bundled by my I; fasthamer's default SOMA-X hand backend is used instead. The MANO model remains separately licensed by its authors.

The my I 5.3 hand-control adapter, palm-local index mapping, 12-cell pointer, physical-contact calibration, and gesture state machine are original integration code; they are not copied from AirCursor, KineMouse, or another desktop-mouse project.
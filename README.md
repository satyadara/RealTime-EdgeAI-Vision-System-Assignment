# Edge Vision Assignment – Real-Time Multi-Camera Industrial System 

Assignment Overview
This repository contains supporting artifacts for my assignment submission:  

"Real-time multi-camera quality inspection and worker safety monitoring on automotive / electronics assembly lines"

The design is an edge-first production-grade vision system using NVIDIA Jetson hardware, DeepStream 7.0, TAO Toolkit (transfer learning/pruning/QAT), and TensorRT (INT8 optimization with DLA offload).

Key highlights from the submitted PDF:
- 4–8 fixed cameras per zone  
- Mandatory capabilities: object detection, semantic segmentation, tracking/counting/anomalies, image stitching, unsupervised clustering  
- Target hardware: Jetson Orin Nano 8GB / Orin NX / AGX primary, Jetson Nano 4GB fallback  
- Power: 15–22 W average  
- Latency: <50 ms end-to-end for critical alerts  
- Inference: <18 ms per 1080p frame (4-stream batch)  
- Engine size after optimization: 18–32 MB  

 Repo Contents
- README.md → This overview  
- deepstream_sample_config.txt → Illustrative DeepStream configuration snippet (multi-stream setup)  
- dbscan_clustering_example.py → Simple Python script demonstrating DBSCAN for unsupervised defect pattern discovery  

 Main Submission Files (submitted via Google Form)
- Main assignment document (PDF)  
- Architecture diagram (separate PDF/PNG)  

References
- NVIDIA DeepStream SDK Documentation  
- NVIDIA TAO Toolkit User Guide  
- TensorRT Developer Guide  

This repo is minimal and illustrative — intended to show basic implementation thinking behind the design described in the PDF.

For any questions or discussion, feel free to reach out!

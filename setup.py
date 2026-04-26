from setuptools import setup, find_packages

setup(
    name="onepose_workspace",
    version="0.1",
    # This adds the core folders to the python search path
    package_dir={"models": "oneposeviagen/SpaTrackerV2", 
                 "sam2": "oneposeviagen/SAM2-in-video",
                 "am3r": "oneposeviagen/Amodal3R",
                 "fpose": "oneposeviagen/fpose",
                 "trellis": "oneposeviagen/trellis"},
    packages=find_packages(where='models', include=['models*']) + 
            find_packages(where='sam2', include=['sam2*']) + 
            find_packages(where='am3r', include=['am3r*']) + 
            find_packages(where='fpose', include=['fpose*']) + 
            find_packages(where='trellis', include=['trellis*']),
)
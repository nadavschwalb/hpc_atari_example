# ACFR HPC ATARI Training Job Example
> **Note:** this example is heavily based on slurm_gpu_test so please read it carefully [slrum_gpu_test](https://github.com/acfr/slurm_gpu_test/blob/master/README.md)

## Overview
this is an example demonstrating how to dockerize and prepare your job for the ACFR HPC running *slurm*


## Tips
1. your docker will have access to the HPC GPU's and CPU's.  
it is your responibility that any code that is running is utilizing the hardware so create multiple subprocess not multiple jobs.

2. in the HPC controller you will run your [run script](/scripts/run.sh), it is used to configure all the SBATCH parameters and environment variables you will pass to the job. 

3. mount your job logs and outputs and make sure progress is saved even if the job is canceled or exits on an exeption to non volitile memory.

## Running the example

### 1. build the latest image
```bash
cd hpc_atari_example
./script/build
```

### 2. install enroot (creates the sqsh file you will copy to the hpc controller)
```bash
# install enroot (required to build custom containers for slurm)
arch=$(dpkg --print-architecture)
curl -fSsL -O https://github.com/NVIDIA/enroot/releases/download/v3.5.0/enroot_3.5.0-1_${arch}.deb
sudo apt install -y ./enroot_3.5.0-1_${arch}.deb
```

### 3. create the squashfs *.sqsh* file
```bash
./script/export hpc_atari:latest
```

> **Note:** Remove the pervious squashfs file before exporting if it exists.

### 4. copy squashed image and run.sh script to your HPC controller user space
```bash
scp hpc_atari+latest.sqsh <acfr_username>@diana.acfr.usyd.edu.au:/home/<acfr_username>@acfr.usyd.edu.au
scp scripts/run.sh <acfr_username>@diana.acfr.usyd.edu.au:/home/<acfr_username>@acfr.usyd.edu.au
```

### 5. ssh into HPC controller (diana) to start job
```bash
ssh <acfr_username>@diana.acfr.usyd.edu.au
chmod +x run.sh
sbatch -w <node> run.sh
```
>**Note:** you have three nodes to choose from (hades,erinyes,persephone)

## CheatSheet
a few usefull slurm commands

### find your jobid
run ``` squeue ``` to list current jobs
the jobs states are *R (RUNNING)* *CG (COMPLETING)* *CF (CONFIGURING)* *S (SUSPENDED)*

### See the job output
run ``` tail -f <job_name>_<job_id>.log ``` to see your job stdout and stderr

### node info
use ``` sinfo -v ``` for basic node info

to see node available resource run ``` sinfo -o [format] ```

%P → Partition name  
%N → Node list (hostnames)  
%c → Number of CPUs per node  
%m → Memory per node (MB)  
%G → Generic resources (GRES, like GPUs)  
%C → CPU state breakdown (allocated/idle/other/total)  
%e → Free memory  
%X → Sockets per node  
%Y → Cores per socket  
%Z → Threads per core  

> **Note:** %G is especially useful so that you can specifiy the correct gpu resource in the SBATCH SLURM directives in run.sh


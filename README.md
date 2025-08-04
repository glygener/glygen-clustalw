
Edit conf/config.json and run the following

1) Create image
```
$ python3 create_image.py
```

2) Create container
```	
$ python3 create_container.py
```


3) Start container
```	
#$ docker run -itd -v /data/shared/glygen:/data/shared/glygen --name running_clustalw glygen/clustalw
sudo systemctl start docker-glygen-clustalw.service
```

4) Running clustawl	
```
$ docker exec -t running_clustalw /app/bin/clustalw2 -infile=/data/clustalw/input.fasta -outfile=/data/clustalw/output.aln -output=fasta
```




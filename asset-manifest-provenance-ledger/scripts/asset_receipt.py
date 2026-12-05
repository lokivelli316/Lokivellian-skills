#!/usr/bin/env python3
import argparse, hashlib, json, pathlib, datetime

p=argparse.ArgumentParser()
p.add_argument("asset")
p.add_argument("--model", required=True)
p.add_argument("--job-id", default="")
p.add_argument("--source-url", default="")
p.add_argument("--prompt-sha256", default="")
a=p.parse_args()

path=pathlib.Path(a.asset)
data=path.read_bytes()
receipt={
  "path": str(path),
  "sha256": hashlib.sha256(data).hexdigest(),
  "bytes": len(data),
  "created_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
  "model": a.model,
  "job_id": a.job_id,
  "source_url": a.source_url,
  "prompt_sha256": a.prompt_sha256,
  "status": "RECEIPT_CREATED"
}
print(json.dumps(receipt, indent=2))

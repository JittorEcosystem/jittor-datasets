"""Deterministic offline workloads using official public APIs."""
from provenance import config

def make_workload(task,size):
    if config()['library']=='datasets':
        from datasets import Dataset,disable_progress_bar
        disable_progress_bar();dataset=Dataset.from_dict({'value':list(range(size)),'text':['hello world']*size})
        if task=='map':return lambda:dataset.map(lambda batch:{'squared':[v*v for v in batch['value']]},batched=True,load_from_cache_file=False,keep_in_memory=True)
        if task=='filter':return lambda:dataset.filter(lambda batch:[v%2==0 for v in batch['value']],batched=True,load_from_cache_file=False,keep_in_memory=True)
        raise ValueError('Unknown dataset task')
    from tokenizers import Tokenizer,models,pre_tokenizers
    tok=Tokenizer(models.WordLevel({'[UNK]':0,'hello':1,'world':2},unk_token='[UNK]'));tok.pre_tokenizer=pre_tokenizers.Whitespace()
    texts=['hello world']*size
    if task=='encode':return lambda:tok.encode_batch(texts)
    if task=='decode':return lambda:tok.decode_batch([[1,2]]*size)
    raise ValueError('Unknown tokenizer task')

def smoke(torch=None):
    if config()['library']=='datasets':
        from datasets import Dataset
        dataset=Dataset.from_dict({'ids':[[1,2],[3,4]],'label':[0,1]})
        if torch is None:
            result=dataset.with_format('numpy')[:]['ids'];assert result.tolist()==[[1,2],[3,4]]
        else:
            result=dataset.with_format('torch')[:]['ids'];assert isinstance(result,torch.Tensor) and result.device.type=='cpu';assert result.numpy().tolist()==[[1,2],[3,4]]
    else:
        result=make_workload('encode',2)();ids=[row.ids for row in result];assert ids==[[1,2],[1,2]]
        if torch is not None:
            result=torch.tensor(ids,device='cpu');assert result.device.type=='cpu' and result.numpy().tolist()==ids
    return {'task':'arrow-formatting' if config()['library']=='datasets' else 'encode-to-tensor','expected_shape':[2,2],'dtype':str(getattr(result,'dtype','token IDs')),'device':'cpu' if torch else 'host'}

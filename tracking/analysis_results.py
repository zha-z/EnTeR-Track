import _init_paths
import matplotlib.pyplot as plt
plt.rcParams['figure.figsize'] = [8, 8]

from lib.test.analysis.plot_results import plot_results, print_results, print_per_sequence_results
from lib.test.evaluation import get_dataset, trackerlist

trackers = []
dataset_name = 'uav123'

trackers.extend(trackerlist(name='entertrack', parameter_name='entertrack', dataset_name=dataset_name,
                            run_ids=None, display_name='entertrack'))
dataset = get_dataset(dataset_name)


print_per_sequence_results(trackers, dataset, dataset_name, merge_results=False)
print_results(trackers, dataset, dataset_name, merge_results=False, plot_types=('success', 'norm_prec', 'prec'))
# print_results(trackers, dataset, 'UNO', merge_results=True, plot_types=('success', 'prec'))

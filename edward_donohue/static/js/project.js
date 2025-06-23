import '../sass/project.scss';
import Alpine from 'alpinejs'
import iziToast from "izitoast/dist/js/iziToast.min.js";
import axios from "./components/axiosFactory";
import GlobalFunction from './components/sidebar';

/* Project specific Javascript goes here. */

/* Alpine setup */
window.Alpine = Alpine;
Alpine.data('GlobalFunction', GlobalFunction);
Alpine.start();


/* Axios Setup */
window.axios = axios;


/* Setup IziToast */
window.iziToast = iziToast;

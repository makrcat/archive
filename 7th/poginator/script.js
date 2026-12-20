      function r() {
        const nums = ["0", "1", "2", "3", "4" ,"5", "6", "7", "8", "9"];

        percentage = ""
      
        const min = 0;
        const max = 9;
        var randomval = 0;

        for (let i = 0; i < 9; i++) { 
          if (i < 3) {
            var randomval = -1 * Math.floor(Math.random() * (min - max + 1) + min);
            var percentage = percentage + nums[randomval];
          }

          else if (i = 4) {
            var percentage = percentage + "."
          }

          else if (i > 4) and (i < 8) {
            var randomval = -1 * Math.floor(Math.random() * (min - max + 1) + min);
            var percentage = percentage + nums[randomval];
          }

          else if (i = 8) {
            var percentage = percentage + "%"
          }
        } 
          return percentage;
      }
